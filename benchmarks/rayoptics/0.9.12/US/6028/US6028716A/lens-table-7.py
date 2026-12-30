"""Zoom lens, 10 elements, 28.87 to 100.96 mm, f/4.33 to 9.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d11, d13, d19
    1: (2.6, 8.13, 3.11, 3.14, 7.9, 5.16338),
    2: (1.78, 6.0, 5.62, 5.32, 2.07, 27.009918),
    3: (3.17, 0.99, 6.81, 7.05, 0.99, 56.638159),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.2354, -1.566e-05, -5.4231e-08, -1.294e-10),
    10: (3.68674, -6.371e-05, -3.434e-07, -1.145e-08),
    13: (-2.8642, -9.38e-05, 2.964e-07, -8.088e-10),
}  # fmt: skip


def rows(d2, d4, d8, d11, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (53.62, 2.4, 1.84665),  # 1
        (2359.07, d2, None),
        (-47.19, 1.2, 1.6779),
        (20.14, d4, None),
        (15.03, 1.8, 1.80609),  # 5
        (17.51, 3.3, 1.58913),
        (-18.42, 1.0, 1.84665),
        (-37.77, d8, None),
        (0.0, 2.0, None),
        (-19.59, 1.2, 1.80518),  # 10
        (-103.12, d11, None),
        (158.88, 4.9, 1.73077),
        (-14.29, d13, None),
        (-74.61, 1.2, 1.77249),
        (48.59, 2.93, None),  # 15
        (62.86, 2.5, 1.69894),
        (155.09, 4.03, None),
        (-30.71, 1.5, 1.74319),
        (-2469.17, d19, None),  # 19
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
