-- schema.sql
create table products (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null,
  name text not null,
  price numeric(10,2),
  quantity int,
  created_at timestamptz default now()
);

create table audit_logs (
  id bigserial primary key,
  table_name text,
  record_id uuid,
  operation text,
  changed_by uuid,
  created_at timestamptz default now()
); 
