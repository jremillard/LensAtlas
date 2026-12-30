"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d16
    1: (0.93, 0.103, 0.0004178997),
    2: (0.819, 0.174, -0.0009967083),
    3: (0.752, 0.221, -0.00180487),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-90.88597, -0.19844, 1.6695, -2.03244, 0.788764, 0.0820585, 1.2571, -0.957031, 0.769363, -5.15647, 3.24531, 14.5512, -38.8462, 45.0215, -19.978),
    2: (-91.0, -0.148683, 1.24236, 0.615708, -6.08819, 6.43267, 4.01466, -2.82505, -7.4415, 5.22005, -31.7946, 34.9642, -16.9255, 141.498, -150.036),
    7: (0.0, 0.0, -0.110652, 0.0, -0.886733, 0.0, 3.19345, 0.0, -14.3777, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.0, 0.0128963, 0.0, -0.592912, 0.0, 1.20064, 0.0, -7.41409, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-8.106, 0.209, 1.491),  # 1
        (30.76, 0.278, None),
        (-2.202, 0.063, 1.4875),
        (0.888, d4, None),
        (2.572, 0.156, 1.7725),  # 5
        (-3.37, 1.283, None),
        (4.54, 0.288, 1.5686),
        (-1.185, d8, None),
        (-1.236, 0.06, 1.7283),
        (1.775, 0.096, None),  # 10
        (-7.455, 0.314, 1.4875),
        (-1.394, 0.128, None),
        (2.743, 0.384, 1.5891),
        (-1.663, 0.754, None),
        (0.0, 1.271, 1.5163),  # 15
        (0.0, d16, None),  # 16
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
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
