# Облако: как включить просмотр пользователей

Пока `data/cloud.json` пустой, облака в приложении нет: всё хранится только в телефоне у каждого.
Когда ты заполнишь его, в профиле («Я») появится блок «Облако и тренер». Там человек входит по коду из письма,
и его параметры и дневник начинают сохраняться в облаке. Ты видишь всех на странице «Пользователи» (`#admin`).

## 1. Создай проект (≈5 минут)
1. Зарегистрируйся на https://supabase.com и нажми **New project** (бесплатный тариф подходит).
2. Регион — ближайший к пользователям (например, Frankfurt). Пароль базы сохрани у себя, мне он не нужен.

## 2. Создай таблицы
Открой **SQL Editor → New query**, вставь всё ниже, замени `ТВОЯ@ПОЧТА` на свою почту и нажми **Run**.

```sql
create table public.members (
  user_id uuid primary key references auth.users(id) on delete cascade,
  email text,
  name text,
  data jsonb not null default '{}',
  updated_at timestamptz not null default now()
);
create table public.admins (email text primary key);

alter table public.members enable row level security;
alter table public.admins enable row level security;

-- каждый видит и меняет только свою строку
create policy "own row" on public.members for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);
-- админы видят всех
create policy "admins read all" on public.members for select
  using (exists (select 1 from public.admins a where a.email = auth.jwt() ->> 'email'));
-- человек может узнать только, админ ли он сам
create policy "see own admin row" on public.admins for select
  using (email = auth.jwt() ->> 'email');

insert into public.admins (email) values ('ТВОЯ@ПОЧТА');

-- доступ к таблицам для вошедших пользователей (в новых проектах он не выдаётся сам)
grant select, insert, update, delete on public.members to authenticated;
grant select on public.admins to authenticated;
```

Чтобы добавить ещё одного админа, выполни `insert into public.admins (email) values ('другая@почта');`.

## 3. Адрес сайта для ссылки из письма
Без своего SMTP Supabase не даёт менять текст писем, и это не нужно: в стандартном письме приходит ссылка,
приложение её понимает. Нужно только сказать Supabase, куда вести по ссылке:

1. Слева **Authentication → URL Configuration**.
2. В поле **Site URL** впиши `https://wdesolationw.github.io/bestfood/` и нажми **Save**.
3. Ниже, в **Redirect URLs**, нажми **Add URL**, впиши тот же адрес и сохрани.

Человек вводит почту, нажимает «Получить код», открывает письмо и нажимает ссылку — сайт откроется, и он уже вошёл.
Ссылку лучше открывать на том же телефоне и в том же браузере, где он пользуется приложением.

Встроенная почта Supabase отправляет всего несколько писем в час — для проверки хватит. Для реальных пользователей
подключи свой SMTP в **Authentication → Emails → SMTP Settings** (например, бесплатный Resend).
После этого можно по желанию изменить письма **Magic Link** и **Confirm signup** так, чтобы в них был код:
`<p>Твой код: <b>{{ .Token }}</b></p>` — приложение принимает и код, и ссылку.

## 4. Дай мне ключ
В **Project Settings → API** скопируй:
- **Project URL** (вида `https://xxxx.supabase.co`),
- **anon public** key (длинная строка `eyJ...`).

Этот ключ публичный: он и так виден в любом сайте на Supabase, а чужие данные защищают правила из шага 2.
Не присылай **service_role** key — он секретный.

Вставь их в `data/cloud.json` (или пришли мне):

```json
{
  "url": "https://xxxx.supabase.co",
  "key": "eyJ..."
}
```

## Что видно на странице «Пользователи»
- имя, почта, когда человек последний раз заходил;
- его огонёк (серия дней подряд) и калории за сегодня;
- параметры: пол, возраст, рост, вес, активность, цель, норма калорий и белка;
- последние взвешивания;
- дневник за последние 14 дней: что съедено по приёмам пищи, граммы, калории и БЖУ.

Человек в любой момент может выйти или удалить свои данные из облака кнопкой в профиле.
