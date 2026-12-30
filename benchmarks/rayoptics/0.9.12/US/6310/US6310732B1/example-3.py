"""Zoom viewfinder, angular magnification 0.39 to 0.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (22.037, 0.596),
    2: (12.535, 10.098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.43833, -2.3946e-06, -3.5215e-06, 2.4875e-07, -5.5338e-09),
    4: (-0.549576, 5.9016e-05, -1.3415e-06, 2.5966e-08, -1.5907e-10),
    5: (-8.445749, -0.0001322, 4.2543e-06, -4.9102e-07, 1.563e-08),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (36.277, 1.2, 1.49023),  # 1
        (5.773, d2, None),
        (20.928, 6.5, 1.49023),
        (-12.226, d4, None),
        (-19.644, 1.0, 1.49023),  # 5
        (37.641, 15.0, None),
        (0.0, 0.0, None),  # 7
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
print(json.dumps(out))
