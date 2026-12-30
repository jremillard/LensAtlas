"""Zoom lens, 10 elements, 5.07 to 17.5 mm, f/3.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d12, d19, d21
    1: (0.6, 7.0529, 6.88865, 2.78614, 4.07164),
    2: (3.36253, 4.28987, 4.00794, 6.27688, 3.46222),
    3: (6.65076, 1.0, 0.6, 10.65344, 2.49522),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.0255e-05, -2.9963e-06, 1.567e-07, -3.2823e-09),
    6: (0.0, 0.00013596, -3.2171e-06, 1.5396e-07, -3.1268e-09),
    7: (0.0, -0.00033996, 1.0901e-05, -6.3662e-07, 2.9087e-08),
    8: (0.0, -0.00061175, 1.813e-05, -2.4649e-06, 1.2234e-07),
    13: (0.0, -0.00014085, -6.0043e-06, 3.8385e-07, -1.4605e-08),
    14: (0.0, 0.00050254, -1.7048e-06, 3.0575e-07, -1.2763e-08),
    20: (-51.0253, 0.00013159, 3.9588e-05, -3.9795e-06, 0.0),
    21: (0.0, 0.00060395, 2.9117e-05, -3.8238e-06, 2.3728e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (101.058, 0.6, 2.00069),  # 1
        (9.8, 2.0, None),
        (0.0, 7.8, 1.84666),
        (0.0, 0.2, None),
        (16.913, 2.5918, 1.76802),  # 5
        (-14.0938, d6, None),
        (-16.3299, 0.7, 1.77377),
        (13.9182, 0.5637, None),
        (-45.156, 1.7, 1.92286),
        (-9.7361, 0.8923, 1.883),  # 10
        (-61.2033, d11, None),
        (0.0, d12, None),
        (7.922, 1.9956, 1.58313),
        (-39.4331, 0.2, None),
        (8.5926, 2.5, 1.497),  # 15
        (-20.3394, 0.2, None),
        (8.7662, 1.2, 1.51742),
        (36.4003, 0.5781, 2.00069),
        (3.9484, d19, None),
        (-42.8587, 2.0, 1.5311),  # 20
        (-8.0127, d21, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
