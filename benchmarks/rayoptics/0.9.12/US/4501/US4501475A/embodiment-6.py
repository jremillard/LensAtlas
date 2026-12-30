"""Zoom lens, 18 elements, 35.12 to 104.97 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d22, d28, d30
    1: (2.0, 31.67, 7.86, 0.2, 35.32252),
    2: (16.5, 20.29, 4.74, 14.7, 35.32625),
    3: (30.0, 6.5, 5.02, 28.2, 35.3403),
}


def rows(d5, d12, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (1546.649, 2.0, 1.80518),  # 1
        (115.765, 5.0, 1.6223),
        (-293.7, 0.2, None),
        (53.459, 6.0, 1.6968),
        (241.557, d5, None),  # 5
        (384.404, 1.2, 1.816),
        (18.799, 6.55, None),
        (-71.048, 2.3, 1.80518),
        (-38.523, 1.2, 1.816),
        (24025.37, 0.2, None),  # 10
        (34.507, 2.5, 1.80518),
        (90.541, d12, None),
        (42.406, 4.5, 1.62299),
        (-21.548, 1.0, 1.80518),
        (-50.909, 0.2, None),  # 15
        (29.656, 3.0, 1.6968),
        (-112.68, 3.32, None),
        (5325.193, 2.5, 1.80518),
        (-29.859, 1.2, 1.816),
        (68.876, 2.6, None),  # 20
        (-31.877, 1.0, 1.7859),
        (41.754, d22, None),
        (-57.355, 3.0, 1.713),
        (-26.48, 1.0, 1.80518),
        (-29.914, 0.2, None),  # 25
        (268.952, 1.0, 1.834),
        (22.095, 6.5, 1.51633),
        (-54.4, d28, None),
        (41.811, 7.0, 1.51633),
        (228.144, d30, None),  # 30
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
