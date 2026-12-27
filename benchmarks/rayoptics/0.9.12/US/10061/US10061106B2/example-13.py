"""US10061106B2/example-13: zoom lens, 17 elements, 12.36 to 98.01 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.36, 4.08, 0.64, 36.16, 2.51, 5.52),
    2: (34.63, 4.07, 22.24, 12.06, 10.99, 12.4),
    3: (98.01, 4.08, 53.61, 1.3, 19.49, 12.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -5.77781e-06, 1.103e-07, -3.78631e-10, 4.50834e-13, 1.02073e-15, -1.91695e-18),
    7: (0.0, -2.82349e-05, 1.10626e-07, -3.02561e-09, 6.48799e-11, -6.00343e-13, 2.12998e-15),
    14: (0.0, -5.77715e-06, -6.66472e-08, 2.81951e-10, -2.02398e-12, 0.0, 0.0),
    15: (0.0, 1.87021e-05, -7.22335e-08, 2.50887e-10, -1.96088e-12, 0.0, 0.0),
    23: (0.0, 9.56313e-06, 4.31157e-09, 8.43502e-12, 0.0, 0.0, 0.0),
    29: (0.0, 3.70582e-06, -9.46558e-08, 3.92268e-10, -1.24714e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (96.654, 2.5, (1.85478, 24.8)),  # 1
        (68.972, 7.05, (1.497, 81.54)),
        (0.0, 0.15, None),
        (59.662, 5.16, (1.497, 81.54)),
        (174.229, d5, None),  # 5
        (162.713, 1.65, (1.88052, 37.17)),
        (13.85, 7.36, None),
        (-21.183, 1.0, (1.59282, 68.62)),
        (31.779, 4.15, (2.00069, 25.46)),
        (-43.296, 1.35, None),  # 10
        (-21.193, 1.2, (1.83481, 42.73)),
        (-42.594, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (23.901, 4.14, (1.58253, 59.32)),
        (-406.739, 3.84, None),  # 15
        (48.1, 3.7, (1.497, 81.54)),
        (-48.1, 0.5, None),
        (66.0, 1.0, (1.91082, 35.25)),
        (15.507, 3.71, (1.497, 81.54)),
        (50.727, 1.2, None),  # 20
        (24.523, 0.8, (1.85478, 24.8)),
        (17.859, 5.12, (1.58253, 59.32)),
        (-52.522, d23, None),
        (134.838, 0.9, (1.83481, 42.73)),
        (11.0, 3.47, (1.80809, 22.76)),  # 25
        (17.5, d26, None),
        (30.0, 1.2, (2.001, 29.13)),
        (19.799, 10.1, (1.51593, 64.25)),
        (-30.584, 11.14, None),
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
