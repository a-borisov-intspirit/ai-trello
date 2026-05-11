-- BOARDS
create table boards (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  created_at timestamp default now()
);

-- LISTS
create table lists (
  id uuid primary key default gen_random_uuid(),
  board_id uuid references boards(id) on delete cascade,
  title text not null,
  position int not null default 0,
  created_at timestamp default now()
);

-- CARDS
create table cards (
  id uuid primary key default gen_random_uuid(),
  list_id uuid references lists(id) on delete cascade,
  title text not null,
  description text,
  position int not null default 0,
  created_at timestamp default now()
);

-- ADDING COLUMNS ON BOARD CREATION(1st seed)
with new_board as (
  insert into boards (title)
  values ('My board')
  returning id
)
insert into lists (title, board_id, position)
select title, id, position
from new_board,
(
  values
    ('Todo', 1),
    ('In Progress', 2),
    ('Done', 3)
) as l(title, position);

--ADD CARD FUNCTION
create function create_card(
  p_list_id uuid,
  p_title text,
  p_description text default null
)
returns cards as $$
declare
  new_card cards;
begin
  insert into cards (list_id, title, description, position)
  values (
    p_list_id,
    p_title,
    p_description,
    (
      select coalesce(max(position), 0) + 100
      from cards
      where list_id = p_list_id
    )
  )
  returning * into new_card;

  return new_card;
end;
$$ language plpgsql;

-- MOVE CARD FUNCTION
create function move_card_to_end(
  p_card_id uuid,
  p_new_list_id uuid
)
returns cards as $$
declare
  new_pos int;
  updated_card cards;
begin
  select coalesce(max(position), 0) + 100
  into new_pos
  from cards
  where list_id = p_new_list_id;

  update cards
  set
    list_id = p_new_list_id,
    position = new_pos
  where id = p_card_id
  returning * into updated_card;

  return updated_card;
end;
$$ language plpgsql;