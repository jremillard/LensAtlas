"""Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 3.12, 1.61, 1.19, 0.1706349),
    2: (2.45, 0.79, 0.67, 2.13, 0.1705564),
    3: (2.89, 0.35, 1.81, 0.99, 0.1999681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-3.80405, -0.106002, -0.426638, 2.57527, -7.02514, 6.79594),
    12: (-2.43407, -0.00505963, 0.00213343, -0.00134666, 4.49802e-05, 0.0),
    19: (-94.0689, -0.0509988, 0.0624664, -0.0339619, -0.0388921, 0.0424493),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.747, 0.24, 1.84666),  # 1
        (3.961, 1.27, 1.696797),
        (-41.754, 0.04, None),
        (3.151, 0.62, 1.603112),
        (6.914, d5, None),  # 5
        (5.095, 0.12, 1.882997),
        (1.037, 0.54, None),
        (-1.566, 0.28, 1.66532),
        (1.339, 0.41, 1.84666),
        (22.243, d10, None),  # 10
        (0.0, 0.19, None),
        (2.178, 0.88, 1.58313),
        (-2.476, 0.12, 1.84666),
        (-3.174, 0.04, None),
        (2.304, 0.14, 1.84666),  # 15
        (1.773, d16, None),
        (2.676, 0.12, 1.84666),
        (1.527, 0.64, 1.58313),
        (-6.039, d19, None),
        (0.0, 0.71, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
