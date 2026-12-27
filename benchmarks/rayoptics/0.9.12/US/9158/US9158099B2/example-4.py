"""US9158099B2/example-4: zoom lens, 11 elements, 4.62 to 132.2 mm, f/3.36 to 7.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d21
    1: (4.62, 3.36, 0.31, 20.93, 2.07, 5.64, 5.71),
    2: (23.76, 5.49, 13.29, 7.05, 6.88, 11.22, 4.25),
    3: (132.2, 7.44, 24.64, 0.54, 6.31, 18.63, 0.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 6.95097e-05, 2.13361e-06, 0.0),
    9: (0.0, 1.32456e-06, 2.1551e-06, 0.0),
    13: (0.0, -3.46827e-04, -2.72804e-06, -5.85149e-09),
    14: (0.0, 4.71774e-04, -4.72805e-06, 1.84083e-07),
    20: (0.0, -2.64793e-04, 0.0, 0.0),
    21: (0.0, 1.05141e-04, 1.89001e-07, -6.95062e-09),
}  # fmt: skip


def rows(d5, d11, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.993, 0.7, (1.91082, 35.25)),  # 1
        (20.432, 2.55, (1.497, 81.54)),
        (-1195.431, 0.15, None),
        (19.471, 2.1, (1.497, 81.54)),
        (96.944, d5, None),  # 5
        (51750.697, 0.32, (1.91082, 35.25)),
        (6.034, 2.7, None),
        (-10.572, 0.4, (1.74156, 49.21)),
        (18.207, 0.1, None),
        (14.599, 1.45, (1.94595, 17.98)),  # 10
        (-42.442, d11, None),
        (0.0, 0.66, None),  # 12: stop
        (6.123, 1.87, (1.58313, 59.38)),
        (-17.594, 1.25, None),
        (281.206, 0.4, (1.91082, 35.25)),  # 15
        (4.5, 2.1, (1.58313, 59.38)),
        (-12.416, d17, None),
        (-30.599, 0.4, (1.5311, 55.91)),
        (8.315, d19, None),
        (5060.788, 2.05, (1.5311, 55.91)),  # 20
        (-8.85, d21, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),  # 25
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
