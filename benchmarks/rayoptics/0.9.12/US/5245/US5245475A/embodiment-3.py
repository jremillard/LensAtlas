"""Endoscope objective, 7 elements, 10 to 18.914 mm, f/4.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d8, d13, d15
    1: (2.118, 3.53, 0.847, 6.24086),
    2: (3.232, 0.487, 2.776, 6.24301),
}


def rows(d5, d8, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4426, 1.51633),  # 1
        (0.0, 1.3719, None),
        (6.208, 0.593, 1.72),
        (-6.208, 0.354, 1.80518),
        (276.9352, d5, None),  # 5
        (-4.4263, 0.6519, 1.85026),
        (-1.8721, 0.354, 1.6968),
        (4.4745, d8, None),
        (8.0397, 1.2082, 1.61765),
        (-6.2215, 0.0885, None),  # 10
        (4.0919, 2.1154, 1.51633),
        (-4.0919, 0.354, 1.85026),
        (8.8045, d13, None),
        (0.0, 0.4426, 1.51633),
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
