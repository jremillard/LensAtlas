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
    1: (2.4, 13.0, 0.8),
    2: (7.12, 3.96, 5.12),
    3: (4.02, 0.33, 11.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (8.13, 0.000339, -4.65e-06, 7.01e-09),
    8: (1.41, 0.000267, 6.19e-07, 2.05e-08),
    9: (-41.83, 0.000137, -7.6e-08, -9.92e-07),
    14: (-2.76, 3.2e-05, 3.24e-06, -3.28e-09),
}  # fmt: skip


def rows(d2, d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.5, 1.0, 1.58752),  # 1
        (7.78, d2, None),
        (-61.51, 1.0, 1.58752),
        (11.23, d4, None),
        (16.75, 2.8, 1.49329),  # 5
        (-9.72, 0.5, None),
        (5.97, 1.9, 1.49329),
        (9.55, d8, None),
        (15.0, 11.13, 1.58752),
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
