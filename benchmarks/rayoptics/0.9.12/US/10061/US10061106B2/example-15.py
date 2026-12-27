"""US10061106B2/example-15: zoom lens, 18 elements, 12.36 to 98.01 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d24, d27
    1: (12.36, 4.08, 0.9, 38.09, 2.84, 3.99),
    2: (34.63, 4.08, 25.97, 14.02, 10.91, 12.18),
    3: (98.01, 4.08, 53.97, 1.3, 20.96, 13.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -3.8882e-06, 1.87086e-07, -7.95151e-10, 1.25527e-12, 0.0, 0.0),
    7: (0.0, -2.7773e-05, 8.80767e-08, 1.51145e-09, -7.73362e-12, 1.5363e-14, -1.43758e-16),
    14: (0.0, -1.05694e-05, -6.4547e-08, 1.20208e-10, 1.00841e-12, 0.0, 0.0),
    15: (0.0, 1.25817e-05, -8.27502e-08, 2.56287e-10, 6.01735e-13, 0.0, 0.0),
    24: (0.0, 5.60083e-07, 1.19957e-08, -8e-11, 0.0, 0.0, 0.0),
    30: (0.0, 5.86052e-06, -3.89769e-08, 5.06557e-11, -1.39335e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d24, d27):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.549, 2.5, (1.85478, 24.8)),  # 1
        (68.094, 7.1, (1.497, 81.54)),
        (-51694.132, 0.15, None),
        (61.764, 5.04, (1.497, 81.54)),
        (179.112, d5, None),  # 5
        (-1061.313, 1.65, (1.88227, 37.18)),
        (15.238, 7.37, None),
        (-21.012, 1.0, (1.59282, 68.62)),
        (40.169, 4.69, (2.00069, 25.46)),
        (-36.096, 1.35, None),  # 10
        (-20.354, 1.2, (1.83481, 42.73)),
        (-38.76, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (23.691, 4.57, (1.58253, 59.32)),
        (-426.121, 4.89, None),  # 15
        (282.161, 3.09, (1.497, 81.54)),
        (-38.945, 0.5, None),
        (80.781, 1.0, (1.91082, 35.25)),
        (17.475, 4.79, (1.497, 81.54)),
        (-108.796, 1.2, None),  # 20
        (30.543, 0.8, (1.85478, 24.8)),
        (21.495, 0.01, (1.56384, 60.67)),
        (21.495, 3.98, (1.58253, 59.32)),
        (-217.658, d24, None),
        (447.009, 0.9, (1.83481, 42.73)),  # 25
        (11.964, 3.2, (1.80809, 22.76)),
        (20.628, d27, None),
        (30.0, 1.4, (2.001, 29.13)),
        (20.227, 9.98, (1.51593, 64.25)),
        (-30.226, 13.77, None),  # 30
        (0.0, 4.0, (1.51633, 64.14)),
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
