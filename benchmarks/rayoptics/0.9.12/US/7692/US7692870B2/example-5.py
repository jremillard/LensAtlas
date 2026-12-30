"""Zoom lens, 13 elements, 1 to 22.521 mm, f/2.88 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d17, d20, d23, d25
    1: (0.14, 7.982, 0.299, 2.474, 1.087, 0.222804),
    2: (5.904, 1.856, 2.256, 1.144, 2.417, 0.223397),
    3: (7.993, 0.69, 3.039, 0.979, 2.582, 0.224674),
    4: (9.144, 0.298, 3.43, 2.46, 1.101, 0.230319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -0.0334259, 0.0, 0.0, 0.0),
    17: (0.1078, 0.0184724, 0.0212785, 0.0103078, 0.0117476),
    21: (0.0, -0.00192126, 0.00426335, -0.00445547, 0.00170572),
}  # fmt: skip


def rows(d5, d12, d17, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (12.358, 0.261, 1.90366),  # 1
        (8.01, 0.871, 1.497),
        (-95.889, 0.037, None),
        (7.745, 0.667, 1.497),
        (30.201, d5, None),  # 5
        (9.103, 0.131, 1.883),
        (1.632, 0.928, None),
        (-5.585, 0.112, 1.834),
        (6.36, 0.06, None),
        (3.545, 0.653, 1.92286),  # 10
        (-20.985, 0.112, 1.72),
        (15.842, d12, None),
        (0.0, 0.485, None),
        (1.561, 0.653, 1.497),
        (-8.973, 0.296, None),  # 15
        (8.067, 0.186, 1.68893),
        (2.797, d17, None),
        (5.593, 0.284, 1.48749),
        (-3.185, 0.112, 1.51742),
        (3.325, d20, None),  # 20
        (3.552, 0.43, 1.883),
        (-4.402, 0.103, 1.92286),
        (-78.128, d23, None),
        (0.0, 0.267, 1.5168),
        (0.0, d25, None),  # 25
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
