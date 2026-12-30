"""Zoom lens, 15 elements, 1 to 19.7 mm, f/1.65 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d20, d23, d31
    1: (0.22, 7.28, 0.5, 2.68, 1.461094),
    2: (5.4, 2.11, 2.22, 0.96, 1.438651),
    3: (6.86, 0.65, 1.12, 2.06, 1.432849),
}


def rows(d6, d14, d20, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (15.257, 0.3, 1.846659),  # 1
        (7.634, 0.36, None),
        (10.87, 0.99, 1.603112),
        (-84.464, 0.05, None),
        (6.156, 1.33, 1.603112),  # 5
        (95.517, d6, None),
        (22.162, 0.15, 1.882997),
        (1.597, 0.5, None),
        (-4.863, 0.15, 1.834),
        (4.907, 0.27, None),  # 10
        (3.799, 0.62, 1.846659),
        (-4.675, 0.03, None),
        (-3.804, 0.17, 1.785896),
        (217.759, d14, None),
        (0.0, 0.42, None),  # 15
        (53.443, 0.85, 1.583126),
        (-4.258, 0.05, None),
        (5.595, 1.05, 1.719995),
        (-2.961, 0.25, 1.846659),
        (-12.916, d20, None),  # 20
        (-4.385, 0.17, 1.603112),
        (1.992, 0.49, 1.846659),
        (3.225, d23, None),
        (9.664, 0.75, 1.583126),
        (-4.531, 0.05, None),  # 25
        (3.53, 0.17, 1.846659),
        (1.79, 0.03, None),
        (1.812, 1.06, 1.51633),
        (-18.764, 0.49, None),
        (0.0, 1.07, 1.51633),  # 30
        (0.0, d31, None),  # 31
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
