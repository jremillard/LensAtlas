"""Zoom projection lens, 13 elements, 1 to 1.8 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d15, d22, d26
    1: (1.234, 0.572, 0.523, 0.068, 0.01, -0.028895),
    2: (0.264, 0.245, 0.1, 0.923, 0.874, -0.02881),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.651, -0.01581, 0.01157, 0.003191, 0.0007834),
    4: (-0.091, -0.04116, 0.002111, 0.004449, -0.0001313),
}  # fmt: skip


def rows(d6, d10, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.073, 0.177, 1.713),  # 1
        (1.421, 0.316, None),
        (2.089, 0.101, 1.53039),
        (1.275, 0.766, None),
        (-3.322, 0.078, 1.497),  # 5
        (3.322, d6, None),
        (5.592, 0.239, 1.834),
        (-5.592, 0.01, None),
        (3.111, 0.253, 1.801),
        (10.075, d10, None),  # 10
        (-4.674, 0.186, 1.58913),
        (-2.372, 0.071, 1.84666),
        (-6.824, d13, None),
        (3.156, 0.253, 1.7725),
        (-5.74, d15, None),  # 15
        (1.876, 0.101, 1.6398),
        (1.082, 0.459, None),
        (-0.911, 0.066, 1.80518),
        (3.098, 0.381, 1.497),
        (-1.3, 0.01, None),  # 20
        (11.046, 0.351, 1.762),
        (-1.811, d22, None),
        (3.578, 0.303, 1.834),
        (-14.723, 0.626, None),
        (0.0, 1.382, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
print(json.dumps(out))
