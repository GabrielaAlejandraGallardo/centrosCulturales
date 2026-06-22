# TODO

- [ ] Fix Django admin registration conflict for `Profesor`.
  - [ ] Remove `admin.site.register(Profesor)` from `disciplina/admin.py` (keep only `Disciplina` and `Lugar`).
  - [ ] Ensure `Profesor` remains registered via `profesor/admin.py` using `@admin.register(Profesor)`.
- [ ] Run server / `makemigrations` / `migrate` / sanity-check admin.

