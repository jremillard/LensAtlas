"""Zoom lens, 7 elements, 21.9 to 56.1 mm, f/5.1 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (6.2, 4.251369),
    2: (0.77, 32.88185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.58852, -5.28961e-05, 4.14231e-06, 1.85178e-10, 7.65831e-11),
    4: (0.39968, 9.42627e-06, 6.48244e-06, 1.39374e-08, 5.72503e-10),
    8: (4.1999, 0.000130549, 8.6349e-07, -4.22957e-08, -4.40237e-10),
    9: (2.49034, 0.000722814, 4.30777e-07, -9.81102e-09, -1.60338e-09),
    10: (7.74971, 0.000479624, 1.2786e-07, -8.69028e-08, 8.74971e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-10.689, 1.47, 1.84665),  # 1
        (-14.998, 0.1, None),
        (16.224, 2.37, 1.58913),
        (47.351, 2.97, None),
        (0.0, 1.54, 1.48749),  # 5
        (-33.386, 0.1, None),
        (23.737, 2.53, 1.48749),
        (-19.488, d8, None),
        (-13.358, 1.45, 1.49023),
        (-19.745, 0.1, None),  # 10
        (-148.94, 1.6, 1.80518),
        (-41.459, 3.36, None),
        (-7.409, 1.01, 1.8155),
        (-27.964, d14, None),  # 14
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
print(json.dumps(out))
