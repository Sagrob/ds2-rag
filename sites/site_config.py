from sites.equipment.armors import ARMORS_SITES
from sites.equipment.items import ITEMS_SITES
from sites.equipment.rings import RINGS_SITES
from sites.equipment.shields import SHIELDS_SITES
from sites.equipment.upgrades import UPGRADES_SITES
from sites.equipment.weapons import WEAPONS_SITES
from sites.equipment.magics import SORCERIES_SITES, PYROMANCIES_SITES, MIRACLES_SITES, MAGIC_SITES, HEXES_SITES

SITES_BY_CATEGORY = {
    #"Weapons": WEAPONS_SITES,
    #"Magic":   MAGIC_SITES + SORCERIES_SITES + PYROMANCIES_SITES + MIRACLES_SITES + HEXES_SITES,
    #"Upgrades": UPGRADES_SITES,
    "Rings": RINGS_SITES,
    #"Shields": SHIELDS_SITES,
    #"Armor": ARMORS_SITES,
    #"Items": ITEMS_SITES
}

RESTRICTED_SITES = [site for sites in SITES_BY_CATEGORY.values() for site in sites]

