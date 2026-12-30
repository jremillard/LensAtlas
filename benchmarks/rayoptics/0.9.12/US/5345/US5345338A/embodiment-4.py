"""Zoom lens of a copying machine, 186.8 to 211 mm, 0.5 to 2 times, 5 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11
    1: (18.79, 6.64, 5.75, 264.35),
    2: (5.33, 5.93, 2.91, 330.93),
    3: (1.0, 5.7, 2.0, 402.55),
    4: (2.31, 5.7, 5.93, 469.42),
    5: (6.38, 5.7, 18.14, 521.22),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-133.12, 3.5, 1.5182),  # 1
        (-881.95, d2, None),
        (47.8, 6.3, 1.713),
        (204.01, d4, None),
        (-179.59, 4.5, 1.6398),  # 5
        (42.38, 4.2, None),
        (0.0, 0.5, None),
        (74.51, 5.0, 1.7883),
        (-113.97, d9, None),
        (240.55, 3.0, 1.5168),  # 10
        (89.52, d11, None),  # 11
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
