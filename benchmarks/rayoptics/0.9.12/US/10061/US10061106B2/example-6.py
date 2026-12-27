"""US10061106B2/example-6: zoom lens, 17 elements, 12.35 to 98.01 mm, f/4.05 to 4.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.35, 4.05, 0.6, 35.4, 2.54, 4.98),
    2: (34.62, 4.07, 16.72, 9.82, 13.52, 11.77),
    3: (98.01, 4.06, 52.69, 1.3, 19.51, 13.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.88239e-05, 3.02782e-07, -1.26448e-09, 2.0703e-12),
    7: (0.0, -4.82209e-05, 1.4415e-07, 2.12599e-09, -1.43449e-11),
    14: (0.0, -1.44228e-05, -1.81726e-08, 4.98079e-11, 0.0),
    15: (0.0, 1.95511e-05, -3.48201e-08, 1.12912e-10, 0.0),
    23: (0.0, 7.9646e-06, 1.93548e-08, -3.83185e-11, 0.0),
    27: (0.0, 1e-06, 4.26086e-08, -9.41927e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.525, 2.3, (1.85478, 24.8)),  # 1
        (68.074, 7.55, (1.497, 81.54)),
        (-767.529, 0.15, None),
        (62.581, 4.78, (1.497, 81.54)),
        (174.408, d5, None),  # 5
        (243.654, 1.5, (1.88202, 37.22)),
        (14.287, 7.55, None),
        (-19.803, 1.2, (1.618, 63.4)),
        (38.059, 4.59, (2.00069, 25.46)),
        (-34.196, 1.4, None),  # 10
        (-19.169, 1.3, (1.883, 40.76)),
        (-34.403, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (21.814, 5.18, (1.58313, 59.38)),
        (-91.531, 3.12, None),  # 15
        (290.0, 3.04, (1.497, 81.54)),
        (-36.113, 0.4, None),
        (116.284, 1.0, (1.91082, 35.25)),
        (16.738, 3.29, (1.497, 81.54)),
        (45.083, 1.2, None),  # 20
        (24.279, 0.8, (1.85478, 24.8)),
        (17.124, 5.44, (1.58313, 59.38)),
        (-49.287, d23, None),
        (102.058, 2.91, (1.80809, 22.76)),
        (-24.502, 0.9, (1.8061, 40.92)),  # 25
        (17.396, d26, None),
        (30.0, 9.31, (1.497, 81.54)),
        (-22.231, 1.3, (2.001, 29.13)),
        (-33.019, 11.87, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
