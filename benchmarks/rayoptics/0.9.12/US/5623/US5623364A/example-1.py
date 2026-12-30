"""Zoom lens with image stabilizer, 36 to 192 mm, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d28, d30
    1: (1.0, 25.7115, 9.7906, 7.0, 40.00658),
    2: (22.2337, 14.2204, 4.0221, 22.2692, 40.00746),
    3: (36.9034, 1.0, 1.0, 35.5852, 40.00993),
}


def rows(d5, d13, d20, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (118.4094, 1.2, 1.80518),  # 1
        (63.6333, 7.5, 1.497),
        (-297.8087, 0.2, None),
        (45.1987, 5.652, 1.617),
        (118.4849, d5, None),  # 5
        (87.9833, 1.2, 1.804),
        (17.9732, 5.848, None),
        (-36.315, 1.2, 1.7725),
        (739.2518, 0.2, None),
        (33.8963, 4.528, 1.80518),  # 10
        (-46.9633, 1.457, None),
        (-32.6297, 1.2, 1.7725),
        (80.5582, d13, None),
        (0.0, 1.0, None),
        (94.4482, 2.99, 1.713),  # 15
        (-72.5901, 0.2, None),
        (29.1466, 3.975, 1.50378),
        (-96.2646, 1.044, None),
        (-48.154, 1.2, 1.80518),
        (123.8118, d20, None),  # 20
        (111.9918, 3.172, 1.74),
        (-73.3049, 4.012, None),
        (33.5463, 1.2, 1.80518),
        (19.8208, 2.584, None),
        (79.3901, 2.978, 1.48749),  # 25
        (-152.9729, 2.32, None),
        (19.4257, 2.394, 1.53996),
        (20.7191, d28, None),
        (222.3984, 10.0, 1.83481),
        (187.4712, d30, None),  # 30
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
