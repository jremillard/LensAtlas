"""Viewfinder, 7 elements, angular magnification 0.37 to 1.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10
    1: (25.71, 11.53),
    2: (15.36, 17.93),
    3: (9.76, 27.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.001076, -1.784e-05, 4.593e-07, 0.0),
    5: (0.0, -0.0009575, -9.161e-07, 5.34e-07, -2.065e-08),
    13: (0.0, -0.0001015, 6.566e-06, -5.21e-07, 1.143e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.82, 6.0, 1.49171),  # 1
        (-6.82, 13.0, None),
        (11.04, 4.0, 1.49171),
        (99.6, d4, None),
        (11.6, 3.5, 1.49171),  # 5
        (-7.03, 1.94, None),
        (-44.84, 1.6, 1.80518),
        (7.89, 2.64, None),
        (16.02, 3.5, 1.49171),
        (-10.39, d10, None),  # 10
        (30.0, 3.0, 1.49171),
        (0.0, 20.0, None),
        (17.0, 3.5, 1.49171),
        (-21.51, 16.0, None),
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
