"""Projection zoom lens, 15 elements, 1 to 1.29 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d16, d19, d26, d30
    1: (1.11, 0.313, 1.858, 0.596, 0.012, -0.01370776),
    2: (0.972, 0.884, 1.041, 0.677, 0.313, -0.01773806),
    3: (0.914, 1.349, 0.4, 0.718, 0.507, -0.02188378),
}


def rows(d8, d13, d16, d19, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (4.264, 0.799, 1.7725),  # 1
        (13.604, 0.008, None),
        (3.387, 0.2, 1.713),
        (1.765, 0.658, None),
        (9.242, 0.116, 1.7725),  # 5
        (2.186, 0.593, None),
        (-3.935, 0.096, 1.8052),
        (2.711, d8, None),
        (7.704, 0.133, 1.8052),
        (2.436, 1.092, 1.801),  # 10
        (-3.331, 0.008, None),
        (4.34, 0.229, 1.8052),
        (9.445, d13, None),
        (6.29, 0.569, 1.6393),
        (-2.45, 0.084, 1.804),  # 15
        (4.447, d16, None),
        (0.0, 0.0, None),
        (2.097, 0.197, 1.497),
        (-6.554, d19, None),
        (2.077, 0.084, 1.5814),  # 20
        (1.343, 0.335, None),
        (-1.145, 0.068, 1.699),
        (2.95, 0.454, 1.497),
        (-1.509, 0.008, None),
        (5.369, 0.435, 1.497),  # 25
        (-2.31, d26, None),
        (2.591, 0.339, 1.744),
        (0.0, 0.8, None),
        (0.0, 1.372, 1.5163),
        (0.0, d30, None),  # 30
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
