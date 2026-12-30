"""Zoom viewfinder, angular magnification 0.36 to 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (8.07, 14.403, 9.231),
    2: (4.893, 9.102, 17.708),
    3: (4.423, 1.8, 25.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0018516, -1.4519e-05, -1.7343e-06),
    3: (0.0, -0.00073449, -6.4918e-06, -4.6454e-07),
    7: (0.0, -0.00015786, -8.1448e-07, 4.1679e-08),
    13: (0.0, -0.00012848, -4.336e-07, -8.5149e-09),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-20.3447, 1.0, 1.58362),  # 1
        (4.8808, d2, None),
        (5.8196, 2.7938, 1.4923),
        (-24.5888, 0.2, None),
        (12.5101, 1.5, 1.58362),  # 5
        (5.8819, d6, None),
        (13.581, 2.0134, 1.4923),
        (-20.2297, d8, None),
        (30.0, 11.5, 1.4923),
        (0.0, 1.5088, None),  # 10
        (24.1137, 28.0, 1.4923),
        (0.0, 0.7, None),
        (15.8349, 2.2744, 1.4923),
        (-31.5918, 15.0, None),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
