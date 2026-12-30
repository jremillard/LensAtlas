"""Projection lens with small lateral color for a small panel, 13.5 mm, F/2.75, table 1A. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.6  # nm
STOP = 6
EPD = 0.67  # no value depends on it
DISTANCE = 994.165  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -7.8434e-07, 1.7523e-08, -5.8084e-11, 4.4903e-14, 5.0784e-17, -7.2011e-20),
    2: (-0.87623, 3.1184e-05, 8.6569e-09, 1.7167e-09, -7.3921e-12, 5.7015e-15, 2.6858e-17),
    12: (0.0, 2.3951e-06, 1.1099e-08, 1.6764e-10, 1.2859e-13, -1.5123e-15, -1.8927e-18),
    13: (0.0, 2.0975e-05, 4.4e-08, -6.6749e-11, 1.1233e-12, 2.1064e-17, -1.2502e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.3714, 5.0, 1.49174),  # 1
    (10.6086, 19.08902, None),
    (-34.1021, 2.0, 1.497),
    (45.8791, 4.5, 1.834),
    (-45.8791, 12.81672, None),  # 5
    (0.0, 15.63439, None),
    (-403.8211, 8.0, 1.497),
    (-16.6819, 2.0, 1.7552),
    (-40.3246, 0.5, None),
    (37.7035, 10.0, 1.497),  # 10
    (-37.7035, 0.5, None),
    (-350.0, 5.0, 1.49174),
    (-43.6995, 1.92883, None),
    (0.0, 30.0, 1.5168),
    (0.0, 2.75, 1.45846),  # 15
    (0.0, 4.55807, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
