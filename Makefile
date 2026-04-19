.PHONY: move-codex update list add delete

ifeq ($(OS),Windows_NT)
MOVE_CODEX_CMD = powershell -NoProfile -Command "$$codexHome = $$env:CODEX_HOME; if ([string]::IsNullOrWhiteSpace($$codexHome)) { $$codexHome = Join-Path $$HOME '.codex' }; $$target = Join-Path $$codexHome 'skills'; $$source = Join-Path (Get-Location) 'skills'; if (-not (Test-Path $$source)) { throw 'Source skills directory does not exist.' }; New-Item -ItemType Directory -Force -Path $$target | Out-Null; $$skillDirs = Get-ChildItem -Path $$source -Directory; if ($$skillDirs.Count -eq 0) { Write-Host 'No skill directories found under ./skills'; exit 0 }; foreach ($$dir in $$skillDirs) { Copy-Item -Path $$dir.FullName -Destination (Join-Path $$target $$dir.Name) -Recurse -Force; Write-Host ('Copied ' + $$dir.Name + ' -> ' + $$target) }; Write-Host ('Codex skills directory: ' + $$target)"
UPDATE_CMD = python .\scripts\update_skills.py
LIST_CMD = python .\scripts\manage_skills.py list
ADD_CMD = python .\scripts\manage_skills.py add --skill "$(SKILL)"
DELETE_CMD = python .\scripts\manage_skills.py delete --skill "$(SKILL)"
else
MOVE_CODEX_CMD = sh -c 'codex_home="$${CODEX_HOME:-$$HOME/.codex}"; target="$$codex_home/skills"; source="$$PWD/skills"; if [ ! -d "$$source" ]; then echo "Source skills directory does not exist: $$source" >&2; exit 1; fi; mkdir -p "$$target"; found=0; for dir in "$$source"/*; do if [ ! -d "$$dir" ]; then continue; fi; name=$$(basename "$$dir"); if [ "$$name" = ".gitkeep" ]; then continue; fi; cp -R "$$dir" "$$target/"; echo "Copied $$name -> $$target"; found=1; done; if [ "$$found" -eq 0 ]; then echo "No skill directories found under ./skills"; exit 0; fi; echo "Codex skills directory: $$target"'
UPDATE_CMD = python ./scripts/update_skills.py
LIST_CMD = python ./scripts/manage_skills.py list
ADD_CMD = python ./scripts/manage_skills.py add --skill "$(SKILL)"
DELETE_CMD = python ./scripts/manage_skills.py delete --skill "$(SKILL)"
endif

move-codex:
	$(MOVE_CODEX_CMD)

update:
	$(UPDATE_CMD)

list:
	$(LIST_CMD)

add:
	$(ADD_CMD)

delete:
	$(DELETE_CMD)
