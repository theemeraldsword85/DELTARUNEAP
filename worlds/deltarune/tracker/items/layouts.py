from worlds.deltarune.Items import items, ItemIDs, ItemGroups

item_tracker = [
    {
        "name": "Characters",
        "items": [
            items[ItemIDs.kris],
            items[ItemIDs.progressive_kris_weapons],
            items[ItemIDs.susie],
            items[ItemIDs.progressive_susie_weapons],
            items[ItemIDs.susie_can_wear_ribbons],
            items[ItemIDs.ralsei],
            items[ItemIDs.progressive_ralsei_weapons],
            items[ItemIDs.noelle],
            items[ItemIDs.progressive_noelle_weapons],
            items[ItemIDs.s_r_n_actions],
        ],
    },
    {
        "name": "Chapter 1",
        "items": [
            items[ItemIDs.chapter_1_unlock],
            items[ItemIDs.progressive_ch1_area_unlock],
            items[ItemIDs.bake_sale_ticket],
            items[ItemIDs.castle_key],
            ItemGroups.jevil_keys,
            items[ItemIDs.king_shape_key_piece],
            items[ItemIDs.manual],
            items[ItemIDs.brokencake],
            items[ItemIDs.top_cake],
        ],
    },
    {
        "name": "Chapter 2",
        "items": [
            items[ItemIDs.chapter_2_unlock],
            items[ItemIDs.progressive_ch2_area_unlock],
            items[ItemIDs.safety_vest],
            items[ItemIDs.mansion_reservation],
            items[ItemIDs.keygen],
            items[ItemIDs.emptydisk],
            items[ItemIDs.keygen_2_segment],
            items[ItemIDs.thornring],
        ],
    },
    {
        "name": "Chapter 3",
        "items": [
            items[ItemIDs.chapter_3_unlock],
            items[ItemIDs.progressive_ch3_area_unlock],
            items[ItemIDs.board_2_cartridge],
            items[ItemIDs.vip_pass],
            items[ItemIDs.odd_controller],
            items[ItemIDs.ice_key],
            items[ItemIDs.shelter_key],
            items[ItemIDs.tripticket],
            items[ItemIDs.remote_battery],
        ],
    },
    {
        "name": "Chapter 4",
        "items": [
            items[ItemIDs.chapter_4_unlock],
            items[ItemIDs.progressive_ch4_area_unlock],
            items[ItemIDs.claimbclaws],
            items[ItemIDs.sheetmusic],
            items[ItemIDs.combination_lock_digit],
        ],
    },
    {
        "name": "Chapter 5",
        "items": [
            items[ItemIDs.chapter_5_unlock],
            items[ItemIDs.progressive_ch5_area_unlock],
            items[ItemIDs.petalfeather],
            items[ItemIDs.compliment_list_yellow],
            items[ItemIDs.compliment_list_green],
            items[ItemIDs.jarona_lesson],
            items[ItemIDs.pinkcoin],
            items[ItemIDs.pinkkey],
        ],
    },
    {"name": "All Items", "items": "Everything"},
]
