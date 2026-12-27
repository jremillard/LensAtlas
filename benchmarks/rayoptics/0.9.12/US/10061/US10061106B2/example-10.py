"""US10061106B2/example-10: zoom lens, 17 elements, 12.28 to 97.99 mm, f/4.07 to 4.09. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d23, d26
    1: (12.28, 4.07, 0.6, 36.06, 2.5, 5.65),
    2: (34.62, 4.09, 20.93, 11.53, 11.1, 12.35),
    3: (97.99, 4.09, 52.49, 1.3, 18.71, 12.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.11148e-06, 3.99766e-08, -1.70384e-10, 3.05186e-13),
    7: (0.0, -1.44023e-05, -1.63674e-08, 4.86033e-10, -2.82106e-12),
    14: (0.0, -9.56972e-06, -3.09123e-08, -3.27923e-10, 0.0),
    15: (0.0, 1.51315e-05, -3.70823e-08, -3.59209e-10, 0.0),
    23: (0.0, 8.87338e-06, -1.90718e-10, 0.0, 0.0),
    29: (0.0, -3.51851e-06, -2.18767e-08, -1.07188e-10, -1.48622e-13),
}  # fmt: skip


def rows(d5, d12, d23, d26):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.903, 2.3, (1.85478, 24.8)),  # 1
        (67.906, 7.01, (1.497, 81.54)),
        (0.0, 0.15, None),
        (59.377, 5.29, (1.497, 81.54)),
        (180.701, d5, None),  # 5
        (266.105, 1.5, (1.85135, 40.1)),
        (14.041, 7.4, None),
        (-23.048, 1.2, (1.59282, 68.62)),
        (29.447, 4.2, (2.00069, 25.46)),
        (-47.325, 1.31, None),  # 10
        (-21.94, 1.3, (1.83481, 42.73)),
        (-50.649, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (22.959, 3.91, (1.58313, 59.38)),
        (355.464, 3.67, None),  # 15
        (56.909, 3.67, (1.497, 81.54)),
        (-46.024, 0.5, None),
        (50.779, 1.0, (1.91082, 35.25)),
        (15.223, 3.88, (1.497, 81.54)),
        (54.561, 1.2, None),  # 20
        (24.498, 0.8, (1.85478, 24.8)),
        (17.421, 5.13, (1.59201, 67.02)),
        (-56.759, d23, None),
        (119.978, 0.9, (1.804, 46.57)),
        (10.171, 3.48, (1.80809, 22.76)),  # 25
        (16.076, d26, None),
        (30.0, 1.3, (2.001, 29.13)),
        (19.033, 10.44, (1.51633, 64.14)),
        (-29.578, 10.82, None),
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
