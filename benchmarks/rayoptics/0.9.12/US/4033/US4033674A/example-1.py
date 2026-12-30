"""Zoom lens, 28 elements, 24 to 800 mm, f/1.8 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d26, d29, d34, d49
    1: (0.5517, 235.681, 5.9945, 13.1102, 7.1707, 42.8562, 17.87424),
    2: (183.958, 29.5934, 28.6778, 17.6795, 26.2014, 19.2562, 17.80945),
    3: (228.885, 7.3484, 5.9945, 16.5754, 43.7055, 2.8562, 17.83255),
}


def rows(d8, d13, d16, d26, d29, d34, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (1086.39, 8.0, 1.7552),  # 1
        (283.68, 1.48, None),
        (280.91, 23.31, 1.51633),
        (-1173.26, 0.2, None),
        (289.546, 17.62, 1.51633),  # 5
        (1566.37, 0.2, None),
        (278.268, 13.27, 1.51633),
        (921.892, d8, None),
        (364.93, 3.0, 1.816),
        (70.69, 9.0, None),  # 10
        (-87.0, 2.52, 1.816),
        (96.245, 6.0, 1.92286),
        (-788.25, d13, None),
        (-101.8, 3.02, 1.7859),
        (100.08, 10.0, 1.80518),  # 15
        (-3088.0, d16, None),
        (-2040.0, 6.0, 1.48749),
        (-104.18, 0.2, None),
        (261.69, 6.5, 1.48749),
        (-200.33, 3.511, None),  # 20
        (234.581, 12.782, 1.60311),
        (-88.1214, 3.5, 1.80518),
        (-289.98, 0.2, None),
        (79.5158, 3.0, 1.7552),
        (54.7653, 10.473, 1.62041),  # 25
        (431.943, d26, None),
        (138.145, 5.957, 1.71736),
        (-633.921, 2.5, 1.72),
        (59.18, d29, None),
        (123.27, 4.772, 1.92286),  # 30
        (-382.77, 2.5, 1.816),
        (69.0452, 6.815, None),
        (-74.2236, 2.5, 1.816),
        (413.701, d34, None),
        (-600.211, 7.736, 1.60311),  # 35
        (-109.249, 0.2, None),
        (146.829, 11.823, 1.60311),
        (-139.73, 3.0, 1.80518),
        (1373.05, 0.2, None),
        (129.318, 7.872, 1.60311),  # 40
        (1539.52, 29.808, None),
        (110.432, 3.0, 1.71736),
        (70.8992, 6.566, None),
        (162.808, 6.778, 1.51633),
        (-360.162, 0.2, None),  # 45
        (79.4534, 7.974, 1.51633),
        (347.566, 20.0, None),
        (0.0, 69.2, 1.51633),
        (0.0, d49, None),  # 49
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
