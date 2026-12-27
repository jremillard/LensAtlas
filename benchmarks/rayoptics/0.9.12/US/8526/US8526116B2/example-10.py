"""US8526116B2/example-10: zoom lens, 12 elements, 4.61 to 44.25 mm, f/3.97 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d16, d21, d23
    1: (4.61, 3.97, 0.5, 10.62, 9.01, 7.1, 2.22),
    2: (18.32, 5.64, 7.0, 4.12, 4.24, 6.8, 7.3),
    3: (44.25, 7.0, 10.12, 1.0, 1.4, 1.9, 15.03),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-4.467, 3.91245e-04, -2.16192e-06, 3.03393e-08),
    5: (-3.0, -1.84363e-05, -5.9206e-07, 4.11059e-09),
    6: (-0.046, 3.03309e-05, -5.52836e-07, 1.91955e-09),
    9: (0.0, 1.42686e-04, 0.0, 0.0),
    10: (0.0, -6.35859e-04, -6.24495e-06, 0.0),
    15: (0.0, -3.09946e-04, -5.0302e-06, 0.0),
    20: (0.0, -7.60026e-04, 0.0, 0.0),
    21: (0.0, 2.41202e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.57, 0.62, (1.902, 25.1)),  # 1
        (12.038, 2.73, None),
        (0.0, 11.97, (2.00069, 25.46)),
        (0.0, 0.2, None),
        (21.938, 3.25, (1.497, 81.54)),  # 5
        (-13.773, 0.2, None),
        (29.7, 2.07, (1.69575, 56.39)),
        (-49.852, d8, None),
        (-17.356, 0.4, (1.76802, 49.24)),
        (6.262, 1.3, None),  # 10
        (-16.296, 0.5, (1.883, 40.76)),
        (14.721, 1.72, (1.94595, 17.98)),
        (-30.504, d13, None),
        (0.0, 0.6, None),  # 14: stop
        (7.086, 1.45, (1.58313, 59.38)),  # 15
        (12.916, d16, None),
        (7.273, 2.92, (1.497, 81.54)),
        (-34.798, 0.5, (1.90366, 31.32)),
        (11.203, 0.2, None),
        (10.919, 2.18, (1.525, 55.8)),  # 20
        (-9.055, d21, None),
        (14.809, 1.1, (1.89991, 30.66)),
        (5.293, d23, None),
        (29.036, 2.6, (1.52542, 55.78)),
        (-10.758, 0.15, None),  # 25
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
