"""US8526116B2/example-11: zoom lens, 12 elements, 4.63 to 44.24 mm, f/3.97 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d16, d21, d23
    1: (4.63, 3.97, 0.5, 10.65, 9.16, 6.76, 2.23),
    2: (19.32, 5.55, 7.36, 3.8, 4.51, 6.43, 7.2),
    3: (44.24, 7.0, 10.15, 1.0, 1.23, 1.92, 15.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-4.467, 4.19128e-04, -2.47164e-06, 3.81504e-08),
    5: (-3.0, -1.9114e-05, -7.15817e-07, 5.76963e-09),
    6: (-0.08, 3.31594e-05, -6.59299e-07, 2.84116e-09),
    9: (0.0, 1.45475e-04, 0.0, 0.0),
    10: (0.0, -6.03068e-04, -8.00932e-06, 0.0),
    15: (0.0, -3.28572e-04, -5.0302e-06, 0.0),
    20: (0.0, -6.90145e-04, 0.0, 0.0),
    21: (0.0, 2.97105e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.194, 0.62, (1.902, 25.1)),  # 1
        (11.844, 2.73, None),
        (0.0, 11.97, (2.00069, 25.46)),
        (0.0, 0.2, None),
        (21.524, 3.25, (1.497, 81.54)),  # 5
        (-13.87, 0.2, None),
        (35.864, 2.07, (1.6968, 55.53)),
        (-39.094, d8, None),
        (-19.044, 0.4, (1.76802, 49.24)),
        (6.099, 1.3, None),  # 10
        (-17.782, 0.5, (1.883, 40.76)),
        (14.05, 1.72, (1.94595, 17.98)),
        (-35.404, d13, None),
        (0.0, 0.6, None),  # 14: stop
        (6.857, 1.45, (1.58313, 59.38)),  # 15
        (12.449, d16, None),
        (7.601, 2.92, (1.497, 81.54)),
        (-28.563, 0.5, (1.90366, 31.32)),
        (12.457, 0.2, None),
        (10.745, 2.1, (1.52542, 55.78)),  # 20
        (-9.32, d21, None),
        (15.297, 1.1, (1.90366, 31.32)),
        (5.292, d23, None),
        (32.73, 2.83, (1.52542, 55.78)),
        (-10.51, 0.15, None),  # 25
        (0.0, 0.42, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
