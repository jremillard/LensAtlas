"""Zoom projection lens, 8 elements, 104.43 to 167.1 mm, f/3.8 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d15, d17
    1: (47.03, 0.0, 198.0, 16.1505),
    2: (24.9, 33.87, 198.0, 16.16325),
    3: (5.54, 81.29, 198.0, 16.17693),
}


def rows(d6, d14, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (157.88, 3.9, 1.51633),  # 1
        (49.5, 33.53, None),
        (549.66, 3.1, 1.65844),
        (76.47, 4.81, None),
        (65.45, 5.97, 1.80518),  # 5
        (110.57, d6, None),
        (131.88, 7.13, 1.70154),
        (-161.17, 30.31, None),
        (-48.44, 2.5, 1.80518),
        (921.44, 12.16, None),  # 10
        (-180.91, 9.42, 1.62299),
        (-50.47, 0.2, None),
        (636.66, 6.88, 1.62299),
        (-144.51, d14, None),
        (0.0, d15, None),  # 15
        (140.0, 12.0, 1.51633),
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
