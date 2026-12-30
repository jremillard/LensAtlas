"""Zoom lens, 8 elements, 8.15 to 23.5 mm, f/2.8 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (14.12, 8.85, -0.01977137),
    2: (6.69, 13.87, -0.02584655),
    3: (2.5, 22.03, -0.03750998),
}


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (11.573, 0.8, 1.83481),  # 1
        (5.811, 1.81, None),
        (-76.111, 0.8, 1.83481),
        (14.73, 0.79, None),
        (10.242, 1.45, 1.80518),  # 5
        (32.51, d6, None),
        (12.02, 1.45, 1.62299),
        (32.842, 0.2, None),
        (11.33, 1.44, 1.651),
        (26.752, 0.1, None),  # 10
        (6.993, 2.58, 1.65844),
        (-13.637, 0.8, 1.71736),
        (4.38, 0.41, None),
        (8.94, 1.48, 1.6727),
        (72.84, d15, None),  # 15
        (0.0, 5.0, 1.51633),
        (0.0, d17, None),  # 17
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
