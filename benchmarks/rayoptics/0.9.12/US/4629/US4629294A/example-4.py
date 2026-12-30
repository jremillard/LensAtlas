"""Zoom lens, 16 elements, 29.2 to 84.1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d22, d28
    1: (1.792, 17.096, 1.223, 42.048331),
    2: (13.143, 8.456, 6.563, 51.048453),
    3: (20.845, 2.696, 10.123, 57.049098),
}


def rows(d6, d13, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (115.078, 2.0, 1.80518),  # 1
        (47.832, 1.7, None),
        (56.028, 8.5, 1.65844),
        (310.84, 0.1, None),
        (40.625, 8.0, 1.6968),  # 5
        (362.284, d6, None),
        (151.116, 1.1, 1.883),
        (14.907, 4.2, None),
        (-61.032, 3.4, 1.80518),
        (-14.342, 1.0, 1.863),  # 10
        (143.371, 1.84, None),
        (31.333, 3.0, 1.84666),
        (68.144, d13, None),
        (111.716, 2.5, 1.65844),
        (-62.708, 0.09, None),  # 15
        (37.955, 2.0, 1.72342),
        (199.391, 0.09, None),
        (17.971, 5.86, 1.51742),
        (-112.023, 4.65, 1.84666),
        (15.395, 2.2, None),  # 20
        (-164.076, 2.61, 1.67003),
        (-33.457, d22, None),
        (-38.543, 1.0, 1.7725),
        (60.111, 3.4, 1.51742),
        (-56.694, 0.1, None),  # 25
        (73.843, 6.0, 1.56883),
        (-20.682, 1.0, 1.72916),
        (-28.845, d28, None),  # 28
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
