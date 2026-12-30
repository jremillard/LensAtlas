"""Zoom lens, 10 elements, 1 to 10.12 mm, f/1.85 to 2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d22
    1: (0.17, 3.31, 1.23, 1.017227),
    2: (2.6, 0.47, 0.5, 2.163065),
    3: (3.65, 0.2, 1.07, 0.804607),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.123, 9.955e-05, -4.822e-06, -5.351e-07, 1.27e-07),
    14: (0.0, -0.02005, -0.0005591, -0.0001411, -2.101e-05),
}  # fmt: skip


def rows(d6, d12, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (14.207, 0.251, 1.84666),  # 1
        (5.424, 0.188, None),
        (6.575, 0.816, 1.6968),
        (-37.145, 0.041, None),
        (3.934, 0.816, 1.6968),  # 5
        (16.731, d6, None),
        (13.143, 0.167, 1.7725),
        (1.136, 0.565, None),
        (-2.681, 0.146, 1.72),
        (2.294, 0.209, None),  # 10
        (2.751, 0.46, 1.84666),
        (-36.774, d12, None),
        (0.0, 0.313, None),
        (12.062, 0.627, 1.58313),
        (-2.907, d15, None),  # 15
        (9.259, 0.167, 1.84666),
        (2.282, 0.711, 1.51633),
        (-3.868, 0.209, None),
        (-22.883, 0.502, 1.48749),
        (-2.818, 1.046, None),  # 20
        (0.0, 1.046, 1.51633),
        (0.0, d22, None),  # 22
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
