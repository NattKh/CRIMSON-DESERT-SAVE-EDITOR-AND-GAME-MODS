# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[('libparc_parser.dylib', '.')],
    datas=[('locale', 'locale'), ('knowledge_packs', 'knowledge_packs'), ('abyss_gimmick_templates.json', '.'), ('buff_skill_descriptions.json', '.'), ('community_knowledge_keys.json', '.'), ('dye_slot_counts.json', '.'), ('editor_config.json', '.'), ('editor_version_standalone.json', '.'), ('game_map.json', '.'), ('gimmick_respawn_timers.json', '.'), ('item_category_map.json', '.'), ('item_limits.json', '.'), ('item_names.json', '.'), ('item_templates.json', '.'), ('knowledge_keys_all.json', '.'), ('master_templates.json', '.'), ('max_enchant_map.json', '.'), ('mission_names.json', '.'), ('quest_chains.json', '.'), ('quest_database.json', '.'), ('quest_names.json', '.'), ('quest_stage_map.json', '.'), ('stage_names.json', '.'), ('store_names.json', '.'), ('waypoint_templates_community.json', '.'), ('localizationstring_eng_items.tsv', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='CrimsonSaveEditor',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='CrimsonSaveEditor',
)
app = BUNDLE(
    coll,
    name='CrimsonSaveEditor.app',
    icon=None,
    bundle_identifier=None,
)
