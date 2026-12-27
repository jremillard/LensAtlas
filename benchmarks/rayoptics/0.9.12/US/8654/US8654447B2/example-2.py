"""US8654447B2/example-2: zoom lens, 11 elements, 5.11 to 27.72 mm, f/3.8 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d13, d18, d21
    1: (5.11, 3.8, 0.99, 7.87, 11.21, 2.54, 1.99),
    2: (12.0, 5.73, 4.75, 4.11, 6.07, 3.03, 6.64),
    3: (27.72, 6.0, 7.94, 0.92, 0.93, 3.37, 11.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.33049e-05, -8.78355e-07, 7.00933e-08, -2.92194e-09),
    6: (0.0, 1.098e-04, -2.10331e-07, 3.47631e-08, -2.20072e-09),
    8: (0.0, 2.12359e-04, -1.43073e-05, 2.17913e-06, -8.19098e-08),
    9: (0.0, -1.29404e-06, -3.49457e-05, 5.77659e-06, -2.36586e-07),
    14: (0.0, -1.66309e-04, -7.8932e-07, 3.67215e-08, -6.71321e-10),
    15: (0.0, 1.09962e-04, -9.99558e-07, 5.95137e-08, -8.32521e-10),
    21: (0.0, 3.21183e-04, 0.0, 0.0, 0.0),
    22: (0.0, 4.16527e-04, -8.97402e-06, -3.55028e-07, 3.16309e-08),
    23: (0.0, 5.55075e-04, -1.39024e-05, -6.00202e-07, 4.62669e-08),
}  # fmt: skip


def rows(d7, d12, d13, d18, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.036, 0.7, (2.00069, 25.46)),  # 1
        (11.062, 1.94, None),
        (0.0, 8.17, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (14.487, 2.66, (1.6935, 53.2)),  # 5
        (-13.507, -0.5, None),
        (0.0, d7, None),
        (-12.656, 0.7, (1.77377, 47.17)),
        (61.29, 0.34, None),
        (-68.835, 1.12, (1.94595, 17.98)),  # 10
        (-14.494, 0.5, (1.7725, 49.6)),
        (17.29, d12, None),
        (0.0, d13, None),  # 13: stop
        (9.906, 2.7, (1.4965, 81.53)),
        (-16.014, 0.2, None),  # 15
        (9.235, 2.06, (1.497, 81.61)),
        (210.938, 0.5, (1.60342, 38.03)),
        (23.872, d18, None),
        (20.906, 0.5, (1.90366, 31.32)),
        (4.51, 2.11, (1.497, 81.61)),  # 20
        (9.36, d21, None),
        (15.961, 2.25, (1.53071, 55.6)),
        (-20.066, 4.44, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.41, None),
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
