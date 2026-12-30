"""Zoom lens, 11 elements, 12.5 to 62.5 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.63  # no value depends on it

POSITIONS = {  # d6, d10, d12, d30
    1: (0.7, 1.0, 48.88, 6.522187),
    2: (28.113, 4.166, 18.3, 6.521973),
    3: (48.28, 0.8, 1.5, 6.518825),
}


def rows(d6, d10, d12, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (92.7365, 2.2, 1.80518),  # 1
        (60.2967, 0.11, None),
        (60.9794, 10.6, 1.60311),
        (-472.8215, 0.15, None),
        (63.5129, 3.6, 1.6968),  # 5
        (97.2342, d6, None),
        (44.5902, 1.0, 1.7859),
        (18.9648, 6.0, None),
        (-29.5488, 1.0, 1.7725),
        (66.4946, d10, None),  # 10
        (53.4995, 3.3, 1.84666),
        (-114.1554, d12, None),
        (0.0, 9.0, None),
        (19.4606, 6.0, 1.7859),
        (-75.1103, 0.64, None),  # 15
        (-33.8034, 1.2, 1.85026),
        (21.5338, 7.5431, None),
        (-6552.5276, 3.9, 1.6968),
        (-25.5156, 0.15, None),
        (35.4568, 5.8, 1.6968),  # 20
        (-30.0, 1.0, 1.69895),
        (-430.3189, 2.0, None),
        (0.0, 9.8, 1.51633),
        (0.0, 7.35, 1.54771),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 6.2, 1.60311),
        (0.0, 0.9, None),
        (0.0, 1.7, 1.51633),
        (0.0, d30, None),  # 30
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
