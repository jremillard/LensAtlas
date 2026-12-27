"""US10955644B2/example-1: zoom lens, 22 elements, 101.63 to 394.08 mm, f/4.59 to 5.78. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22, d24
    1: (101.63, 4.59, 14.85, 64.68, 14.82, 16.63, 3.15),
    2: (200.26, 5.15, 48.06, 31.47, 17.0, 13.29, 4.32),
    3: (394.08, 5.78, 77.14, 2.38, 6.05, 25.03, 3.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 4.53077e-07, 1.36401e-09, 1.66252e-12),
    11: (0.0, 4.28061e-07, 1.58387e-09, 6.57722e-13),
    13: (0.0, -2.65536e-06, 1.58078e-09, -1.7471e-12),
    14: (0.0, 2.43516e-06, 1.3099e-09, -1.48814e-12),
    22: (-0.493, 8.72223e-07, -1.58762e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.303, 2.6, (1.95375, 32.32)),  # 1
        (98.205, 9.31, (1.43875, 94.66)),
        (-366.919, 0.2, None),
        (101.412, 7.41, (1.43875, 94.66)),
        (-16090.886, d5, None),  # 5
        (-315.31, 2.46, (1.85478, 24.8)),
        (-75.457, 1.6, (1.48749, 70.23)),
        (36.528, 5.13, (1.8061, 33.27)),
        (45.96, 4.15, None),
        (-63.727, 1.5, (1.80139, 45.45)),  # 10
        (224.152, d11, None),
        (0.0, 1.8, None),  # 12: stop
        (41.917, 6.32, (1.497, 81.54)),
        (-108.431, 5.9, None),
        (87.055, 1.5, (1.85025, 30.05)),  # 15
        (35.172, 10.07, (1.48749, 70.23)),
        (-188.732, 3.12, None),
        (231.965, 4.43, (1.497, 81.54)),
        (-65.44, d19, None),
        (1229.188, 2.18, (1.92286, 18.9)),  # 20
        (-76.155, 1.3, (1.80139, 45.45)),
        (30.101, d22, None),
        (39.71, 1.4, (1.8042, 46.5)),
        (22.41, d24, None),
        (27.72, 3.78, (1.43875, 94.66)),  # 25
        (-162.301, 1.19, None),
        (157.628, 2.45, (1.92286, 20.88)),
        (-119.287, 0.9, (1.48749, 70.23)),
        (28.516, 5.54, None),
        (-50.747, 0.9, (1.6968, 55.53)),  # 30
        (47.12, 2.64, None),
        (42.301, 4.92, (1.6398, 34.46)),
        (-38.471, 1.3, (1.92286, 20.88)),
        (-210.071, 0.3, None),
        (84.758, 9.07, (1.59551, 39.24)),  # 35
        (-25.43, 1.3, (1.92286, 20.88)),
        (-37.648, 30.71, None),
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
