"""Zoom lens, 5 elements, 25 to 60 mm, f/4.65 to 8.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d9, d11
    1: (13.9674, 0.6, 22.1613, 6.996918),
    2: (8.9521, 1.623, 18.1107, 21.819197),
    3: (3.6942, 2.8808, 17.6041, 39.227152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00014831, -7.9763e-08, 1.8412e-09, 2.3448e-10),
    8: (0.0, -6.1758e-06, 7.8212e-07, -8.104e-09, 2.6741e-10),
    10: (0.0, -3.6116e-06, -7.0161e-07, 1.169e-08, -6.7351e-11),
}  # fmt: skip


def rows(d2, d6, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (51.1567, 1.32, 1.72916),  # 1
        (12.3099, d2, None),
        (12.4512, 4.3, 1.60342),
        (-44.7844, 2.539, None),
        (-25.6832, 1.25, 1.80518),  # 5
        (17.9963, d6, None),
        (20.8125, 3.5, 1.53172),
        (-11.9738, 0.8, None),
        (0.0, d9, None),
        (-12.7788, 1.8, 1.72916),  # 10
        (-23.4571, d11, None),  # 11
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
