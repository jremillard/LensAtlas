"""Zoom viewfinder, angular magnification 0.31 to 1.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8
    1: (1.6, 12.0, 0.5),
    2: (5.44, 3.54, 5.13),
    3: (1.57, 0.6, 11.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (8.05, 0.000158, -4.55e-06, 7.35e-09),
    4: (-2.74, -0.00022, 2.86e-07, -6.37e-08),
    8: (2.83, 0.000264, 6.82e-07, 2.03e-08),
    9: (-38.92, 0.000311, 2.23e-06, 0.0),
    14: (-1.7, 5.78e-05, 5.97e-06, -1.07e-08),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.5, 1.0, 1.58752),  # 1
        (6.93, d2, None),
        (-68.99, 1.0, 1.58752),
        (12.71, d4, None),
        (32.15, 1.6, 1.49329),  # 5
        (-8.36, 0.5, None),
        (5.87, 1.5, 1.49329),
        (10.75, d8, None),
        (13.88, 11.85, 1.58752),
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
