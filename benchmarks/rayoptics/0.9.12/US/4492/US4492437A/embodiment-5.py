"""Zoom lens, 15 elements, 292.5 to 102.5 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d25
    1: (45.875, 1.35, 13.0, 69.02975),
    2: (29.279, 28.688, 2.258, 69.031644),
    3: (2.5, 44.073, 13.652, 69.032967),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (91.272, 5.5, 1.48749),  # 1
        (-401.027, 0.15, None),
        (92.639, 6.3, 1.48749),
        (-1165.622, 2.3, 1.80518),
        (211.609, d5, None),  # 5
        (758.633, 4.0, 1.80518),
        (-54.859, 1.4, 1.60311),
        (58.804, 4.0, None),
        (-49.896, 1.4, 1.713),
        (132.829, d10, None),  # 10
        (168.37, 5.0, 1.58913),
        (-30.739, 1.3, 1.8075),
        (-60.998, d13, None),
        (241.851, 4.076, 1.5168),
        (-70.06, 0.1, None),  # 15
        (50.061, 3.752, 1.5168),
        (-135.377, 1.234, 1.8075),
        (110.961, 33.844, None),
        (-70.217, 2.8, 1.70055),
        (-27.5, 1.171, 1.67),  # 20
        (-104.599, 0.91, None),
        (166.599, 1.0, 1.78831),
        (44.766, 13.8, None),
        (-520.697, 4.0, 1.5168),
        (-66.521, d25, None),  # 25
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
