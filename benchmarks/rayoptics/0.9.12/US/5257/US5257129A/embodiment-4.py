"""Zoom viewfinder, angular magnification 0.36 to 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.167, 8.119, 5.266),
    2: (3.345, 7.847, 11.36),
    3: (1.5, 1.5, 19.552),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0020346, 1.9328e-05, -8.9468e-07),
    3: (0.0, -0.0025383, 4.8005e-05, -5.6948e-06),
    5: (0.0, -0.00022834, -4.3132e-05, 3.646e-06),
    7: (0.0, -0.00049891, -2.1135e-06, 7.6789e-07),
    11: (0.0, -0.00026893, -2.3144e-06, -1.2955e-07),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-66.1109, 1.0, 1.58362),  # 1
        (5.7868, d2, None),
        (4.5614, 1.9553, 1.4923),
        (9.4144, d4, None),
        (10.811, 2.0, 1.4923),  # 5
        (-17.2905, d6, None),
        (-68.9557, 10.6673, 1.4923),
        (-27.4038, 2.0, None),
        (13.6488, 32.0, 1.4923),
        (0.0, 1.159, None),  # 10
        (7.018, 4.2547, 1.4923),
        (14.888, 15.0, None),
        (0.0, 0.0, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
