from don_cua_khach import insert_position, orders_of

ORDERS = [("KH01", "GH10021"), ("KH03", "GH10047"), ("KH03", "GH10052"), ("KH03", "GH10088"),
          ("KH05", "GH10113"), ("KH07", "GH10160"), ("KH07", "GH10194")]


def test_kich_ban_cua_de():
    assert orders_of(ORDERS, "KH03") == ["GH10047", "GH10052", "GH10088"]
    assert orders_of(ORDERS, "KH01") == ["GH10021"]
    assert orders_of(ORDERS, "KH04") == []
    assert orders_of(ORDERS, "KH07") == ["GH10160", "GH10194"]


def test_vi_tri_chen_la_vi_tri_dau():
    keys = [o[0] for o in ORDERS]
    assert insert_position(keys, "KH03") == 1
    assert insert_position(keys, "KH07") == 5
    assert insert_position(keys, "KH04") == 4
    assert insert_position(keys, "KH09") == 7
    assert insert_position([], "KH01") == 0


def test_list_rong_va_ngoai_bien():
    assert orders_of([], "KH01") == []
    assert orders_of(ORDERS, "KH00") == []
    assert orders_of(ORDERS, "KH09") == []


def test_nhieu_don_o_giua_va_o_cuoi():
    assert orders_of(ORDERS, "KH05") == ["GH10113"]
    assert orders_of([("KH02", "A"), ("KH02", "B"), ("KH02", "C"), ("KH02", "D")], "KH02") == ["A", "B", "C", "D"]
