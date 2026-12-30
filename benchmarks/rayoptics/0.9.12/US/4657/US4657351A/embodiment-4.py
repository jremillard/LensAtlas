"""Zoom lens, 15 elements, 28.6 to 131 mm, f/4 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d26
    1: (0.5, 20.53, 8.04, 39.50956),
    2: (4.8, 17.63, 7.11, 43.73049),
    3: (12.11, 12.92, 5.38, 51.51799),
    4: (25.25, 4.13, 2.48, 64.59901),
    5: (28.69, 1.2, 2.14, 66.1467),
}


def rows(d5, d12, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (147.9, 2.0, 1.86074),  # 1
        (59.15, 11.0, 1.67025),
        (-231.5, 0.1, None),
        (37.98, 5.8, 1.60311),
        (87.0, d5, None),  # 5
        (67.72, 1.0, 1.84042),
        (15.65, 6.0, None),
        (-22.37, 1.0, 1.84042),
        (50.26, 1.0, None),
        (45.15, 5.0, 1.86074),  # 10
        (-22.3, 1.0, 1.80411),
        (-115.09, d12, None),
        (54.28, 3.0, 1.5168),
        (-80.49, 0.1, None),
        (30.95, 5.4, 1.51835),  # 15
        (-27.32, 1.2, 1.79504),
        (-149.84, d17, None),
        (63.81, 4.5, 1.5168),
        (-214.02, 5.0, None),
        (-107.54, 1.0, 1.79668),  # 20
        (36.93, 2.0, None),
        (-498.39, 4.5, 1.5168),
        (-27.08, 0.1, None),
        (32.7, 9.5, 1.5168),
        (-20.14, 1.0, 1.79631),  # 25
        (-211.97, d26, None),  # 26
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
