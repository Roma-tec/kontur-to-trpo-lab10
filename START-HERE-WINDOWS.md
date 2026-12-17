# Контур ТО · вариант 6

**Сначала** распакуй ZIP. Для просмотра открой отчёт и PDF экранов в `KonturTO-Preview/reports/`.

**Figma:** открой `KonturTO-Preview/figma/README.md`. Импорт в новый пустой Figma Design через локальный плагин и `KonturTO-Figma-Pack.json`; начни Present с S01. Интерактивность — только навигация макета.

**GitHub:** установи Git for Windows и GitHub CLI, открой PowerShell в распакованном каталоге. Восстанови историю в новую папку:

```powershell
.\tools\publish\Restore-Lab.ps1 -Bundle .\KonturTO-Lab10.bundle -Destination .\KonturTO-restored
.\tools\publish\Publish-GitHub.ps1 -LocalRepo .\KonturTO-restored -Repo LOGIN/konturto-trpo-lab10
```

Вторая команда только показывает адрес и ветку. После проверки адреса запускай `.\tools\publish\Auth-GitHub.ps1` и входи официально в браузере. Повтори команду Publish с `-Apply`, если действительно нужна отправка, и подтверди введением точного текста из окна. Скрипт создаёт только новый private репозиторий. Не передавай ключи или токены.

Нет настоящей регистрации, управления оборудованием, сохранения заявок или реального закрытия наряда. Сборка не публиковалась. Реальный Figma Desktop/Present, Windows PowerShell и внешняя отправка не запускались.
