"""US11106021B2/example-2: zoom lens, 27 elements, 10.059 to 407.392 mm, f/2.06 to 3.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d10, d12, d21, d26
    1: (10.059, 2.06, 1.2, 2.0, 136.547, 7.576),
    2: (106.043, 2.06, 17.156, 100.197, 8.603, 21.367),
    3: (407.392, 3.85, 16.823, 121.037, 8.884, 0.579),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    13: (0.0, 3.5830376e-06, 6.319299e-08, -2.1933635e-09, 4.2082595e-11, -5.0799726e-13, 3.8672311e-15, -1.7902791e-17, 4.5886787e-20, -4.9871907e-23),
}  # fmt: skip


def rows(d10, d12, d21, d26):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (5602.63981, 3.0, (1.804, 46.53)),  # 1
        (156.50042, 2.491, None),
        (161.56661, 15.0, (1.43387, 95.18)),
        (-494.65898, 10.734, None),
        (254.02818, 8.441, (1.43387, 95.18)),  # 5
        (-1596.36762, 0.12, None),
        (181.16407, 8.366, (1.43503, 95.06)),
        (1016.32141, 0.12, None),
        (133.6307, 13.433, (1.43387, 95.18)),
        (-1805.13656, d10, None),  # 10
        (-4033.62138, 2.55, (1.53775, 74.7)),
        (1218.32158, d12, None),
        (-125.00012, 1.1, (1.94456, 34.7)),
        (22.63186, 4.763, None),
        (-81.20318, 0.96, (1.7752, 54.61)),  # 15
        (-91.56724, 0.844, None),
        (-48.1771, 3.759, (1.89137, 20.4)),
        (-22.33171, 0.96, (1.89885, 36.67)),
        (199.75434, 0.12, None),
        (61.18091, 4.401, (1.80895, 29)),  # 20
        (-63.07147, d21, None),
        (-73.71221, 3.44, (1.89899, 20.07)),
        (-34.3203, 0.96, (1.9, 37.99)),
        (-115.86534, 0.973, None),
        (-64.19666, 0.96, (1.87556, 41.48)),  # 25
        (-234.49168, d26, None),
        (0.0, 1.671, None),  # 27: stop
        (-1662.30529, 5.334, (1.76385, 48.49)),
        (-53.40895, 0.12, None),
        (78.44936, 8.677, (1.6609, 62.49)),  # 30
        (-47.53906, 1.2, (1.91079, 35.21)),
        (-85.74047, 4.781, None),
        (91.16381, 5.36, (1.58931, 69.59)),
        (-70.24529, 1.28, (1.9, 20.22)),
        (636.76591, 12.197, None),  # 35
        (-53.31083, 1.0, (1.83473, 44.49)),
        (58.25148, 0.395, None),
        (37.30208, 3.087, (1.89999, 20)),
        (69.35698, 57.584, None),
        (567.67184, 3.006, (1.76047, 27.03)),  # 40
        (-83.27423, 1.07, None),
        (89.36448, 1.054, (1.88185, 39.8)),
        (27.03477, 6.863, (1.63365, 63.66)),
        (-136.91445, 1.011, None),
        (-65.24557, 5.942, (1.48749, 70.24)),  # 45
        (-20.72072, 1.314, (1.83732, 42.69)),
        (-76.35609, 0.32, None),
        (150.81544, 6.61, (1.48749, 70.24)),
        (-31.8476, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 50
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 11.925, None),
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
