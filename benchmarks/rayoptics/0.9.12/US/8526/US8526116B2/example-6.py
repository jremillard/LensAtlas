"""US8526116B2/example-6: zoom lens, 12 elements, 4.98 to 48.07 mm, f/3.89 to 6.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d14, d15, d22, d24
    1: (4.98, 3.89, 0.5, 13.87, 5.7, 8.8, 1.15),
    2: (14.53, 5.94, 6.98, 7.39, 1.87, 10.57, 3.22),
    3: (48.07, 6.87, 13.59, 0.78, 0.93, 3.67, 11.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -6.25108e-05, -1.72547e-08, -2.08623e-09, 0.0),
    6: (0.0, -5.55562e-06, -8.80122e-08, -2.30137e-09, 0.0),
    9: (0.0, -5.72637e-04, 5.5424e-06, -1.99201e-07, 0.0),
    10: (0.0, -1.53138e-03, -6.16398e-05, -7.50957e-08, -4.5737e-07),
    16: (0.0, -3.90171e-04, -1.32077e-05, -7.49447e-07, -2.55835e-08),
    17: (0.0, -1.5997e-04, -1.50117e-05, -1.89e-06, 3.77025e-08),
    22: (0.0, 5.09649e-04, 1.71231e-06, 3.66261e-06, -1.636e-07),
    25: (0.0, -5.51937e-04, 7.16367e-07, 2.56257e-06, -1.20484e-07),
    26: (0.0, 6.27287e-04, -5.56227e-05, 4.99951e-06, -1.54861e-07),
}  # fmt: skip


def rows(d8, d14, d15, d22, d24):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-35.617, 0.6, (1.91082, 35.25)),  # 1
        (26.397, 1.3, None),
        (0.0, 12.5, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (40.941, 2.54, (1.4971, 81.56)),  # 5
        (-16.57, 0.2, None),
        (12.788, 2.21, (1.497, 81.61)),
        (-1110.979, d8, None),
        (23.733, 0.45, (1.8061, 40.88)),
        (3.999, 2.45, None),  # 10
        (-7.884, 0.4, (1.7725, 49.6)),
        (-20.492, 0.2, None),
        (18.263, 1.29, (1.92286, 20.88)),
        (-39.1, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.798, 2.81, (1.58313, 59.38)),
        (-8284.202, 0.3, None),
        (22.145, 1.37, (1.50212, 53.46)),
        (-2002.086, 0.97, None),
        (-1699.213, 0.4, (1.91082, 35.25)),  # 20
        (5.264, 2.49, (1.4971, 81.56)),
        (-9.833, d22, None),
        (-10.248, 0.4, (1.883, 40.76)),
        (57.41, d24, None),
        (30.0, 2.25, (1.53071, 55.69)),  # 25
        (-8.954, 0.6, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 30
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
