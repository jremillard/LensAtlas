"""Zoom lens, 15 elements, 36.1 to 192.3 mm, f/4.3 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (1.0, 26.0997, 9.6557, 10.868, 40.002473),
    2: (22.3558, 14.3102, 4.0029, 25.4772, 40.001471),
    3: (37.128, 1.0, 1.0489, 38.2818, 39.993298),
}


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (118.4762, 1.2, 1.80518),  # 1
        (63.5264, 7.5, 1.497),
        (-298.9257, 0.2, None),
        (45.3712, 5.645, 1.617),
        (118.7164, d5, None),  # 5
        (88.5311, 1.2, 1.804),
        (17.8729, 5.711, None),
        (-36.8519, 1.2, 1.7725),
        (482.4223, 0.2, None),
        (34.0995, 4.563, 1.80518),  # 10
        (-46.6526, 1.572, None),
        (-32.2022, 1.2, 1.7725),
        (89.4593, d13, None),
        (0.0, 1.0, None),
        (89.3633, 3.045, 1.713),  # 15
        (-70.7554, 0.2, None),
        (28.7598, 4.163, 1.50378),
        (-110.4685, 1.418, None),
        (-49.2476, 1.82, 1.80518),
        (104.0668, d20, None),  # 20
        (104.3552, 4.063, 1.74),
        (-71.7427, 2.646, None),
        (33.1108, 1.2, 1.80518),
        (19.725, 2.686, None),
        (82.4287, 2.984, 1.48749),  # 25
        (-144.2658, 2.019, None),
        (19.4733, 2.419, 1.53996),
        (20.9557, d28, None),
        (-131.5403, 6.0, 1.883),
        (-150.3102, d30, None),  # 30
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
