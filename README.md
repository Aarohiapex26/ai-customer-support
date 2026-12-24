# Knowledge base setup

The Supabase migration creates the `knowledge_base` table. Apply pending migrations, then seed its entries from the Markdown files:

```powershell
uv run python -m scripts.load_database
uv run python -m scripts.seed_knowledge_base
```

Before loading, install and authenticate the Supabase CLI and link this project with `supabase link`. The loader runs `supabase db push` to apply the existing migrations; it does not reset the database. The seed script inserts or updates one row per `##` heading. Running it again updates those rows, including any dashboard edits to matching entries.

The guide's expected result is 20 entries across six sections: brand-and-tone (3), escalation-rules (2), paddle-boards (5), returns-and-warranty (3), shelving (4), and shipping (3).