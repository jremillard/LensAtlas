"""Zoom lens, 12 elements, 28.86 to 101.58 mm, f/3.06 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16, d22
    1: (9.49, 1.56, 9.64, 6.986666),
    2: (5.78, 5.74, 3.97, 25.136011),
    3: (0.79, 8.67, 0.79, 55.113735),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (6.017, -6.89e-05, -6.114e-07, -4.934e-09),
    16: (-2.445, -0.0001158, 1.246e-07, -1.894e-09),
}  # fmt: skip


def rows(d6, d10, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (101.89, 2.85, 1.51633),  # 1
        (-61.28, 0.84, None),
        (-39.42, 1.2, 1.804),
        (17.9, 1.07, None),
        (19.6, 3.35, 1.84665),  # 5
        (95.82, d6, None),
        (16.21, 0.9, 1.84665),
        (11.92, 4.8, 1.48749),
        (-19.85, 0.9, 1.84665),
        (-27.78, d10, None),  # 10
        (0.0, 3.5, None),
        (-26.05, 2.42, 1.80518),
        (-45.55, 0.56, None),
        (-34.59, 1.0, 1.65159),
        (310.25, 5.8, 1.77249),  # 15
        (-13.79, d16, None),
        (-28.83, 2.3, 1.84665),
        (-20.42, 0.24, None),
        (-25.56, 1.3, 1.69679),
        (-131.56, 3.53, None),  # 20
        (-20.55, 1.5, 1.77249),
        (204.29, d22, None),  # 22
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
