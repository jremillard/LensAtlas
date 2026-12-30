"""Zoom lens, 17 elements, 14.85 to 100.361 mm, f/2.1 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it
DISTANCE = 692.785  # of the object

POSITIONS = {  # d7, d14, d19, d24, d31
    1: (0.548, 47.815, 2.022, 12.195, 37.405),
    2: (10.025, 31.427, 10.785, 10.332, 37.405),
    3: (12.452, 26.502, 13.958, 9.657, 37.405),
    4: (16.767, 16.401, 21.306, 8.095, 37.405),
    5: (18.663, 11.276, 25.011, 7.618, 37.405),
    6: (19.34, 8.671, 28.84, 5.718, 37.405),
}


def rows(d7, d14, d19, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (84.814, 1.5, 1.80518),
        (37.0, 6.5, 1.6935),
        (502.938, 0.2, None),  # 5
        (34.343, 4.5, 1.67025),
        (86.012, d7, None),
        (44.392, 1.2, 1.7481),
        (17.804, 5.3, None),
        (-85.837, 1.1, 1.7481),  # 10
        (39.416, 0.2, None),
        (31.834, 5.0, 1.80518),
        (-60.0, 1.0, 1.77279),
        (37.586, d14, None),
        (85.366, 2.7, 1.49782),  # 15
        (-26.0, 1.0, 1.80518),
        (-44.12, 0.2, None),
        (32.726, 2.6, 1.49782),
        (-160.705, d19, None),
        (-125.126, 2.4, 1.80518),  # 20
        (-18.5, 1.0, 1.6172),
        (39.4101, 3.0, None),
        (-17.063, 1.0, 1.744),
        (-80.15, d24, None),
        (-120.081, 3.5, 1.80454),  # 25
        (-28.085, 0.2, None),
        (1558.537, 5.5, 1.49782),
        (-17.5, 1.0, 1.80518),
        (-42.177, 0.2, None),
        (45.122, 4.0, 1.49782),  # 30
        (-57.094, d31, None),  # 31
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["m_4"] = abs(magnification(lens))
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["m_5"] = abs(magnification(lens))
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_6"] = abs(magnification(lens))
print(json.dumps(out))
