"""Endoscope objective, 7 elements, 10 to 19.055 mm, f/4.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d8, d15
    1: (1.356, 2.979, 6.032843),
    2: (3.847, 0.488, 6.033433),
}


def rows(d5, d8, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4435, 1.51633),  # 1
        (0.0, 1.3306, None),
        (6.6339, 0.5766, 1.72),
        (-6.6339, 0.4435, 1.80518),
        (0.0, d5, None),  # 5
        (-3.7801, 0.6533, 1.85026),
        (-1.7534, 0.3548, 1.6968),
        (5.0275, d8, None),
        (12.6349, 1.1495, 1.61765),
        (-5.3982, 0.0887, None),  # 10
        (4.4471, 2.2177, 1.51633),
        (-4.4471, 0.3548, 1.85026),
        (14.4769, 3.024, None),
        (0.0, 0.4435, 1.51633),
        (0.0, d15, None),  # 15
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
print(json.dumps(out))
