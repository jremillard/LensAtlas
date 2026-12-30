"""Zoom lens for a copying machine, 6 elements, 209.7 to 185.5 mm, f/7 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d11, d13
    1: (1.991, 4.245, 387.3281),
    2: (12.599, 16.391, 236.2858),
    3: (13.0, 16.0, 515.3853),
}


def rows(d2, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-86.91, 3.6, 1.5407),  # 1
        (-184.61, d2, None),
        (39.66, 7.0, 1.7495),
        (-287.93, 4.3, None),
        (-124.74, 2.2, 1.8052),  # 5
        (38.71, 3.5, None),
        (0.0, 4.6, None),
        (-87.56, 3.5, 1.6398),
        (-59.75, 2.2, None),
        (86.9, 8.0, 1.7755),  # 10
        (-605.51, d11, None),
        (271.91, 3.5, 1.5407),
        (97.19, d13, None),  # 13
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
