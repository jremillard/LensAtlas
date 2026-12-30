"""Zoom viewfinder, angular magnification 0.31 to 1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8
    1: (1.6, 12.8, 0.3),
    2: (6.18, 3.31, 5.22),
    3: (1.56, 0.23, 12.92),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (8.0, 0.000173, -4.14e-06, 6.17e-09),
    4: (-4.83, -0.000254, -4.61e-07, -6.37e-08),
    8: (2.24, 0.000258, 5.86e-07, 2.02e-08),
    9: (-41.31, 0.000269, 2.55e-06, 7.54e-10),
    14: (-1.59, 6e-05, 6.09e-06, -1.82e-08),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.5, 1.0, 1.58752),  # 1
        (7.19, d2, None),
        (-34.01, 1.0, 1.58752),
        (15.34, d4, None),
        (12.04, 1.6, 1.49329),  # 5
        (-10.84, 0.3, None),
        (5.18, 1.5, 1.49329),
        (6.89, d8, None),
        (14.61, 11.38, 1.58752),
        (-15.0, 2.5, None),  # 10
        (0.0, 14.86, 1.58752),
        (0.0, 0.53, None),
        (13.24, 2.5, 1.49329),
        (-12.5, 13.0, None),
        (0.0, 0.0, None),  # 15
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
