"""Zoom lens, 11 elements, 6.5 to 52 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18
    1: (0.80457, 15.97931, 5.15045, 5.80356),
    2: (11.58624, 5.19763, 8.68515, 2.26885),
    3: (14.188, 2.59588, 4.06815, 6.88586),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -5.2779e-05, -7.8025e-07, 7.9088e-09, 1e-20),
    13: (0.0, 3.1602e-05, 3.3513e-07, -7.1465e-09, 1e-20),
    19: (0.0, -0.00014466, 7.7631e-07, 1.7114e-07, 1e-20),
    20: (0.0, 0.0001223, 3.0096e-06, 1.1846e-07, 1e-20),
}  # fmt: skip


def rows(d5, d10, d16, d18):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (81.91319, 1.0, 1.85504),  # 1
        (28.0, 3.3, 1.800858),
        (-105.6638, 0.1, None),
        (16.26863, 2.2, 1.800858),
        (29.02864, d5, None),  # 5
        (21.62268, 0.9, 1.80832),
        (5.95909, 2.6, None),
        (-7.76253, 0.9, 1.751509),
        (8.64659, 2.2, 1.85504),
        (-74.36993, d10, None),  # 10
        (0.0, 2.0, None),
        (-111.52465, 2.2, 1.57125),
        (-16.57092, 0.1, None),
        (17.82037, 4.8, 1.54344),
        (-9.31563, 1.0, 1.85504),  # 15
        (-13.92172, d16, None),
        (-48.03107, 1.0, 1.8393),
        (22.24873, d18, None),
        (62.786, 3.0, 1.51872),
        (-9.78884, 5.0, None),  # 20
        (0.0, 4.52, 1.54622),
        (0.0, 1.65, 1.51872),
        (0.0, 0.95265, None),  # 23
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
