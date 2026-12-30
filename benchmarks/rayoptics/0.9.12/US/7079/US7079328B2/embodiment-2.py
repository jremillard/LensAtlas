"""Zoom lens, 9 elements, 5.6 to 16.8 mm, f/2.8 to 5.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (11.2349, 2.8963, 2.2103),
    2: (5.5422, 3.837, 6.9622),
    3: (0.1, 8.5123, 7.729),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00049528, -2.4701e-06, 2.311e-08),
    3: (0.0, -0.00021296, -4.2742e-07, 2.9407e-08),
    8: (0.0, -0.00058394, -4.0436e-06, -3.7473e-07),
    18: (0.0, 0.00095204, -1.6085e-05, 2.5809e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-10.41, 11.0, 1.5091),  # 1
        (0.0, 0.67, None),
        (-10.88, 1.0, 1.6204),
        (23.19, 1.9, None),
        (29.47, 1.37, 1.7552),  # 5
        (-52.76, d6, None),
        (0.0, 0.0, None),
        (30.73, 1.37, 1.7),
        (-20.07, 0.1, None),
        (11.11, 3.54, 1.4875),  # 10
        (-8.53, 0.1, None),
        (15.11, 1.53, 1.6204),
        (-18.43, 1.0, 1.7408),
        (5.27, d14, None),
        (14.03, 1.1, 1.744),  # 15
        (5.36, d16, None),
        (21.09, 2.1, 1.575),
        (-7.31, 0.1, None),
        (0.0, 1.2, 1.5163),
        (0.0, 1.34, 1.5477),  # 20
        (0.0, 0.3, None),
        (0.0, 0.75, 1.5163),
        (0.0, 1.19, None),  # 23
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
