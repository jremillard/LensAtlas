"""Zoom lens, 10 elements, 24.7 to 70.3 mm, f/4.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d21
    1: (11.4, 5.912403),
    2: (3.74, 32.565799),
    3: (1.61, 53.649712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (3.58997, 0.000257546, 2.82428e-06, 6.28954e-08, 1.99016e-09),
    19: (3.58997, -1.15099e-05, 8.06532e-07, -2.9875e-08, 4.08289e-10),
}  # fmt: skip


def rows(d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (64.099, 1.44, 1.712995),  # 1
        (254.729, 0.52, None),
        (-70.406, 1.0, 1.620041),
        (112.401, 1.0, None),
        (-64.274, 1.45, 1.834),  # 5
        (-30.941, 0.2, None),
        (-24.524, 1.0, 1.563839),
        (-2336.477, 0.55, None),
        (59.925, 1.0, 1.72727),
        (48.076, 0.65, None),  # 10
        (-65.165, 3.4, 1.51633),
        (-6.852, 1.54, 1.799516),
        (-12.587, 0.89, None),
        (-55.092, 2.3, 1.48749),
        (-9.335, 0.5, None),  # 15
        (0.0, 0.1, None),
        (0.0, d17, None),
        (-39.969, 2.3, 1.72782),
        (-18.079, 3.12, None),
        (-9.09, 1.7, 1.804),  # 20
        (-76.462, d21, None),  # 21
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
