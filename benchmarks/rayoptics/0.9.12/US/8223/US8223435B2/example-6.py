"""Projection zoom lens, 16 elements, 1 to 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d10, d13, d25, d31
    1: (0.766, 2.529, 0.32, 0.022, -0.003848934),
    2: (0.401, 1.106, 1.128, 1.003, -0.01584363),
    3: (0.391, 0.036, 1.44, 1.771, -0.02746546),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.67166, -0.0274772, 0.423685, -0.268043, -0.02778, 0.0699783, 0.00516195, -0.0149718, -0.00349758, 0.00468938, -0.00057324),
    2: (-1.73118, -0.0221019, 0.376675, -0.229714, -0.0131976, 0.0207797, 0.0127402, 0.000229543, -0.00301162, 0.000342322, -1.90667e-05),
    16: (0.0, 0.0, -0.317938, 0.0, -0.328441, 0.0, -0.901064, 0.0, 1.68989, 0.0, 0.0),
    17: (0.0, 0.0, -0.146904, 0.0, -0.129239, 0.0, -0.467603, 0.0, 0.743656, 0.0, 0.0),
    26: (0.0, 0.0, -0.111954, 0.005113, 0.0439253, -0.00277527, -0.0119212, 0.0203275, -0.0137522, 0.0, 0.0),
    27: (0.0, 0.0, -0.10723, 0.0119766, 0.0358815, 0.00468661, -0.000328331, -0.0100365, 0.0023201, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d10, d13, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-2.251, 0.227, 1.491),  # 1
        (-2.541, 0.076, None),
        (36.413, 0.087, 1.5891),
        (1.393, 0.495, None),
        (-3.633, 0.077, 1.618),  # 5
        (3.254, d6, None),
        (334.459, 0.215, 1.5814),
        (-3.487, 0.009, None),
        (2.938, 0.177, 1.7283),
        (9.538, d10, None),  # 10
        (2.991, 0.212, 1.6259),
        (-1.93, 0.058, 1.8052),
        (-4.048, d13, None),
        (-2.416, 0.052, 1.7292),
        (8.518, 0.146, None),  # 15
        (-1.321, 0.217, 1.5686),
        (-0.983, 0.009, None),
        (86.81, 0.059, 1.8044),
        (1.643, 0.328, 1.4388),
        (-1.379, 0.035, None),  # 20
        (-1.143, 0.07, 1.834),
        (5.074, 0.346, 1.497),
        (-1.551, 0.009, None),
        (7.698, 0.49, 1.4388),
        (-1.376, d25, None),  # 25
        (-8.834, 0.164, 1.491),
        (11.569, 0.009, None),
        (16.803, 0.223, 1.8052),
        (-4.089, 1.973, None),
        (0.0, 1.691, 1.5163),  # 30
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
