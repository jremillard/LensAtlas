"""Projection lens with variable focal length, 7 elements, 1 to 1.2 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d7, d9, d13, d17
    1: (0.596, 1.101, 0.142, 0.183, 0.0001053624),
    2: (0.426, 0.971, 0.435, 0.189, -0.001897473),
    3: (0.339, 0.893, 0.618, 0.172, -0.003789011),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-11.69145, -0.0671645, 1.35165, -1.27867, 0.105577, -0.0185155, 0.635804, -0.156238, 0.328155, -1.36382, 0.623476, 2.73734, -6.9536, 6.89594, -2.44708),
    2: (-14.16051, -0.0299078, 1.35724, 0.0794719, -3.21556, 2.41653, 1.23564, -0.456259, -0.937813, 2.53372, -7.48528, 4.61811, -6.93237, 19.5132, -12.4593),
}  # fmt: skip


def rows(d4, d7, d9, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-1.31, 0.166, 1.491),  # 1
        (-2.188, 0.362, None),
        (-2.704, 0.065, 1.4875),
        (1.145, d4, None),
        (3.035, 0.252, 1.804),  # 5
        (-3.395, 0.835, None),
        (0.0, d7, None),
        (-96.49, 0.14, 1.713),
        (-1.753, d9, None),
        (-1.385, 0.058, 1.7847),  # 10
        (2.452, 0.048, None),
        (20.305, 0.334, 1.713),
        (-1.661, d13, None),
        (2.156, 0.314, 1.713),
        (-3.146, 0.753, None),  # 15
        (0.0, 1.268, 1.5163),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
