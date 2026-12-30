"""Zoom lens, 13 elements, 56.7 to 289.3 mm, f/4.16 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d24
    1: (3.68849, 38.32357, 11.10247, 49.368434),
    2: (33.26701, 19.12045, 10.67706, 69.034043),
    3: (46.4363, 1.20703, 12.88161, 84.78785),
}


def rows(d5, d10, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (78.99097, 5.66338, 1.48749),  # 1
        (-920.706, 0.15, None),
        (75.88704, 2.6, 1.834),
        (41.6649, 7.70231, 1.497),
        (566.634, d5, None),  # 5
        (-363.861, 1.4, 1.713),
        (18.37204, 3.97396, 1.80518),
        (45.97589, 2.84206, None),
        (-44.2167, 1.1, 1.804),
        (251.943, d10, None),  # 10
        (146.9739, 2.74541, 1.63854),
        (-65.8563, 0.15, None),
        (29.49638, 4.38952, 1.497),
        (-341.682, 1.66962, None),
        (0.0, 0.49722, None),  # 15
        (23.57055, 3.4819, 1.48749),
        (51.57009, 1.212, None),
        (2696.722, 4.11863, 1.84666),
        (31.79237, d19, None),
        (44.80326, 2.07965, 1.83481),  # 20
        (14.03633, 1.74153, 1.64769),
        (22.37989, 7.89662, None),
        (32.23191, 2.58522, 1.6398),
        (1657.931, d24, None),  # 24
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
print(json.dumps(out))
