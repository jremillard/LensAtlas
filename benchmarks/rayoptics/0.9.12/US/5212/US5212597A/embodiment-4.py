"""Projection lens for a television tube, 141.3 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 3345.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.388379e-07, -1.4934589e-11, -3.4017095e-16, -1.5157502e-19),
    2: (0.0, -1.8252131e-10, 1.3048477e-11, -7.9512398e-16, -1.5102665e-19),
    3: (0.0, 7.292617e-07, -7.1952844e-11, 6.5703992e-15, -2.3831746e-19),
    4: (0.0, 4.7976189e-07, -7.7347947e-11, 6.2969385e-15, -3.0835876e-19),
    12: (0.0, -7.3751856e-07, 3.6380528e-11, -1.1923846e-15, -4.3385064e-20),
    13: (0.0, -4.1432901e-07, -1.2070956e-11, 3.5537837e-14, -1.151537e-17),
    14: (0.0, 1.3033266e-07, -1.7801316e-10, 9.3210856e-14, -1.9754168e-17),
    15: (0.0, -1.2150742e-07, -2.8274213e-11, 4.7945056e-15, 3.3695125e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (464.02, 12.0, 1.49217),  # 1
    (1036.95, 28.63, None),
    (-99.388, 9.0, 1.49217),
    (-101.774, 24.25, None),
    (164.174, 30.02, 1.61399),  # 5
    (-200.14, 4.5, 1.84841),
    (-2237.24, 0.98, None),
    (201.83, 4.75, 1.6127),
    (111.49, 0.98, None),
    (103.12, 35.0, 1.64556),  # 10
    (-600.28, 50.06, None),
    (-445.45, 8.0, 1.49217),
    (-290.69, 25.74, None),
    (-65.582, 4.9, 1.49217),
    (930.53, 5.4, None),  # 15
    (0.0, 6.5, 1.54212),
    (0.0, 4.81, 1.43),
    (0.0, 5.75, 1.57125),
    (0.0, 0.0, None),  # 19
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
