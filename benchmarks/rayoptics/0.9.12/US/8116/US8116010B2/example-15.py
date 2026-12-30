"""Projection lens with variable focal length, 7 elements, 1 to 1.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d7, d9, d13, d17
    1: (0.918, 1.108, 0.109, 0.038, -0.001320832),
    2: (0.734, 1.031, 0.305, 0.102, -0.003796491),
    3: (0.632, 0.99, 0.436, 0.114, -0.005311338),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (9.08199, -0.23793, 1.64356, -1.91712, 0.645029, -0.0435991, 1.26667, -0.82095, 1.08856, -4.95585, 3.32481, 14.2369, -41.3979, 45.4717, -18.1254),
    2: (-36.22532, -0.192253, 1.8582, 0.35472, -6.63218, 5.86649, 4.4376, -0.73336, -4.7026, 6.19977, -36.7678, 26.0732, -28.2464, 146.702, -124.537),
    8: (0.0, 0.0, -0.111805, 0.0, -0.61789, 0.0, 1.40068, 0.0, -8.20641, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.0349844, 0.0, -0.322689, 0.0, 0.0259781, 0.0, -2.77559, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d7, d9, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (5.088, 0.19, 1.491),  # 1
        (2.048, 0.409, None),
        (-5.144, 0.064, 1.4875),
        (1.016, d4, None),
        (3.378, 0.182, 1.804),  # 5
        (-2.886, 0.209, None),
        (0.0, d7, None),
        (-4.16, 0.287, 1.5686),
        (-1.097, d9, None),
        (-1.204, 0.06, 1.8052),  # 10
        (2.871, 0.159, None),
        (38.705, 0.313, 1.713),
        (-1.419, d13, None),
        (2.126, 0.341, 1.6779),
        (-4.771, 0.707, None),  # 15
        (0.0, 1.268, 1.5163),
        (0.0, d17, None),  # 17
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
