create table public.cotizaciones (
  id bigint generated always as identity primary key,
  creado timestamptz not null default now(),
  nombre text not null,
  contacto text not null,
  servicio text not null,
  mensaje text not null
);
-- Sin políticas: solo el servidor (con la secret key) puede leer y escribir
alter table public.cotizaciones enable row level security;
