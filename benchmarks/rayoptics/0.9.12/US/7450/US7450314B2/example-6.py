"""Zoom lens, 9 elements, 6.61 to 31.76 mm, f/2.8 to 3.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d14, d16
    1: (0.57, 10.66, 0.39, 3.32, 4.06),
    2: (6.12, 6.3, 2.63, 6.96, 3.22),
    3: (11.47, 0.43, 0.29, 10.94, 2.83),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.83244e-05, -1.28024e-07, 0.0, 0.0),
    2: (0.0, 1.2173e-05, -3.83119e-09, 0.0, 0.0),
    3: (0.0, 0.000239553, -2.82074e-06, 1.20596e-07, -2.14299e-09),
    4: (-0.619, 0.000224098, 1.75073e-06, 3.0803e-07, -6.71731e-10),
    9: (-0.785, 0.000549617, 1.15403e-05, -2.6016e-07, -2.62162e-08),
    11: (0.0, 0.00125458, 3.33752e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (14.558, 3.24, 1.43875),  # 1
        (-52.051, d2, None),
        (-44.85, 0.8, 1.883),
        (9.992, 2.19, None),
        (-8.538, 0.7, 1.58913),  # 5
        (35.581, 1.47, 1.92286),
        (-25.525, d7, None),
        (0.0, 0.37, None),
        (7.8, 2.6, 1.77377),
        (-6.8, 0.6, 1.68893),  # 10
        (19.25, d11, None),
        (5.36, 2.1, 1.883),
        (-93.009, 0.5, 2.00069),
        (4.176, d14, None),
        (20.185, 2.35, 1.80518),  # 15
        (-18.062, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 20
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
