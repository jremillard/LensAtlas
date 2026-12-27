"""US10527827B2/example-2: zoom lens, 24 elements, 7.877 to 174.865 mm, f/1.87 to 2.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d12, d19, d22, d25, d31
    1: (7.877, 1.87, 1.0, 1.397, 65.789, 10.567, 34.999),
    2: (24.339, 1.87, 31.387, 5.248, 14.454, 16.657, 46.004),
    3: (75.066, 1.87, 50.352, 3.998, 2.513, 13.683, 43.206),
    4: (174.865, 2.76, 56.293, 1.397, 4.919, 1.048, 50.095),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    5: (-0.01357009, -9.3766584e-08, -2.0627742e-10, 7.6277539e-13, -1.5395189e-15, 1.8218882e-18, -1.2660968e-21, 4.7799189e-25, -7.5518447e-29),
    10: (0.0, -9.7672447e-08, -1.153702e-10, 3.9861629e-13, -7.0290437e-16, 6.9775885e-19, -3.885335e-22, 1.102614e-25, -1.1636351e-29),
    13: (0.0, 2.4634002e-06, 2.6576085e-08, -1.0752697e-09, 2.0607529e-11, -2.1740445e-13, 1.2632571e-15, -3.780484e-18, 4.5625097e-21),
}  # fmt: skip


def rows(d12, d19, d22, d25, d31):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-158.02765, 2.0, (1.738, 32.26)),  # 1
        (152.49383, 0.779, (1.62342, 22.44)),
        (173.67264, 10.108, (1.48749, 70.24)),
        (-197.56453, 0.12, None),
        (686.72741, 5.947, (1.43387, 95.18)),  # 5
        (-198.96329, 7.769, None),
        (196.99496, 5.623, (1.43387, 95.18)),
        (-442.59846, 0.12, None),
        (129.51983, 5.995, (1.53775, 74.7)),
        (-3600.71841, 0.8, None),  # 10
        (64.63154, 5.136, (1.72916, 54.68)),
        (124.44778, d12, None),
        (127.53411, 0.8, (2.001, 29.13)),
        (16.66175, 4.415, None),
        (-70.33787, 0.8, (1.95375, 32.32)),  # 15
        (150.14448, 1.243, None),
        (-61.07077, 5.534, (1.89286, 20.36)),
        (-12.64992, 0.8, (1.95375, 32.32)),
        (734.99166, d19, None),
        (83.4127, 3.525, (1.73337, 33.43)),  # 20
        (-31.25494, 0.8, (1.91802, 36.2)),
        (-47.07679, d22, None),
        (-30.6913, 0.81, (1.82261, 36.42)),
        (52.19481, 2.887, (1.89286, 20.36)),
        (-80.18523, d25, None),  # 25
        (0.0, 2.0, None),  # 26: stop
        (-391.53916, 3.003, (1.79143, 40.03)),
        (-44.70738, 0.12, None),
        (67.26786, 5.782, (1.49933, 80.1)),
        (-37.1087, 0.8, (1.95375, 32.32)),  # 30
        (-160.23482, d31, None),
        (146.80358, 4.4, (1.50583, 58.93)),
        (-48.67604, 2.841, None),
        (44.64265, 5.245, (1.48749, 70.24)),
        (-61.60518, 0.8, (1.95375, 32.32)),  # 35
        (55.7404, 1.399, None),
        (111.69774, 5.67, (1.48749, 70.24)),
        (-28.37539, 0.8, (1.95375, 32.32)),
        (-66.6945, 1.507, None),
        (87.03786, 3.546, (1.68391, 31.15)),  # 40
        (-71.42318, 0.3, None),
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 10.436, None),  # 45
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
