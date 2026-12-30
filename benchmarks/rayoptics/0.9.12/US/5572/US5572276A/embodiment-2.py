"""Zoom lens, 16 elements, 81.63 to 195 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d30
    1: (2.81, 33.85, 10.58, 43.502168),
    2: (27.34, 18.74, 1.16, 43.504139),
    3: (37.15, 2.5, 7.59, 43.4958),
}


def rows(d8, d15, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (135.202, 4.39, 1.51633),  # 1
        (218.808, 0.2, None),
        (153.309, 3.4, 1.80518),
        (90.799, 16.92, None),
        (96.331, 11.21, 1.43875),  # 5
        (-534.222, 0.1, None),
        (90.859, 9.47, 1.497),
        (3738.938, d8, None),
        (203.381, 1.8, 1.51633),
        (49.29, 7.31, None),  # 10
        (-100.848, 1.7, 1.6968),
        (40.88, 6.57, 1.80518),
        (-2463.027, 2.39, None),
        (-83.113, 1.7, 1.804),
        (202.763, d15, None),  # 15
        (540.384, 4.55, 1.6968),
        (-80.606, 0.2, None),
        (90.812, 6.8, 1.51633),
        (-71.066, 1.7, 1.80518),
        (-537.668, d20, None),  # 20
        (38.217, 4.49, 1.48749),
        (78.07, 0.1, None),
        (31.234, 4.45, 1.497),
        (51.594, 11.41, None),
        (78.207, 2.06, 1.83481),  # 25
        (24.95, 19.58, None),
        (44.116, 5.84, 1.54072),
        (-86.632, 12.92, None),
        (-43.584, 1.5, 1.8061),
        (-96.244, d30, None),  # 30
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
