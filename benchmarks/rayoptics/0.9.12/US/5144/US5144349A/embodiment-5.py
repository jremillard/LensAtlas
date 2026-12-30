"""Viewfinder, 12 elements, angular magnification 0.41 to 1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (20.788, 1.751, 0.449),
    2: (9.183, 8.046, 5.759),
    3: (0.459, 3.934, 18.595),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00016016, -2.0408e-06, 6.8511e-08),
    3: (0.0, -0.00050618, 4.0113e-07, -3.9997e-07),
    7: (0.0, -0.00024422, -4.7637e-06, 2.1689e-07),
    13: (0.0, -0.0004498, -7.8358e-06, -1.8367e-08),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-77.1642, 1.0, 1.58362),  # 1
        (16.4835, d2, None),
        (6.0138, 3.3, 1.4926),
        (0.0, 0.3, None),
        (16.8673, 1.5053, 1.58362),  # 5
        (5.6579, d6, None),
        (9.395, 1.9067, 1.4926),
        (61.9176, d8, None),
        (20.9914, 14.5, 1.4926),
        (-12.9629, 1.5, None),  # 10
        (0.0, 30.0, 1.4926),
        (-66.3806, 0.3, None),
        (6.4227, 2.4035, 1.4926),
        (52.2278, 0.1089, None),
        (4.5066, 3.0, 1.4926),  # 15
        (29.5073, 0.8876, None),
        (-19.5167, 1.5, 1.80518),
        (3.3644, 1.0, None),
        (14.1612, 12.0, 1.4926),
        (-7.0505, 4.8013, None),  # 20
        (8.3199, 3.8, 1.4926),
        (19.2157, 22.5318, None),
        (63.8227, 2.9, 1.4926),
        (-10.8033, 15.0, None),
        (0.0, 0.0, None),  # 25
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
