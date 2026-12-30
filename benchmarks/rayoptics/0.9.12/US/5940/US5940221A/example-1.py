"""Zoom lens, 11 elements, 4.148 to 55.399 mm, f/1.47 to 1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.7, 20.53, 6.8579, 1.9339, 2.558601),
    2: (15.411, 5.819, 2.6329, 6.1589, 2.552553),
    3: (18.7254, 2.5046, 5.2998, 3.492, 2.548926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.67714e-05, 1.10176e-06, -4.88865e-07, 7.01752e-09),
    11: (0.0, -0.000208517, -1.47207e-06, 2.74551e-08, -7.22693e-10),
    12: (0.0, 0.000160091, -2.12074e-06, 7.70408e-08, -1.18345e-09),
    15: (0.0, -0.000111041, -1.71137e-06, 4.77328e-08, -1.05368e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (48.971, 1.2, 1.84666),  # 1
        (24.189, 7.3, 1.62041),
        (-262.0, 0.2, None),
        (21.621, 4.3, 1.6968),
        (64.086, d5, None),  # 5
        (65.769, 0.8, 1.7725),
        (5.836, 3.35, None),
        (-9.174, 0.8, 1.66547),
        (7.072, 2.5, 1.80518),
        (0.0, d10, None),  # 10
        (8.801, 4.3, 1.66547),
        (-20.369, 1.0, None),
        (29.59, 0.8, 1.84666),
        (8.73, d14, None),
        (11.44, 4.3, 1.60602),  # 15
        (-8.13, 0.8, 1.80518),
        (-16.2, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, d19, None),  # 19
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
