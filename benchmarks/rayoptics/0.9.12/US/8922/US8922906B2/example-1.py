"""US8922906B2/example-1: zoom lens, 25 elements, 30.01 to 78.326 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d16, d23, d25
    1: (30.01, 2.65, 1.0, 42.772, 15.54),
    2: (53.417, 2.65, 36.271, 10.031, 13.01),
    3: (78.326, 2.65, 54.414, 3.394, 1.504),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    17: (0.0, 4.7073044e-07, 4.2292257e-09, -5.7510268e-11, 4.9498498e-13, -2.5958644e-15, 8.3139756e-18, -1.5803235e-20, 1.6303214e-23, -6.9841776e-27),
}  # fmt: skip


def rows(d16, d23, d25):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (130.036, 2.3, (1.72916, 54.68)),  # 1
        (40.997, 17.03, None),
        (-78.739, 1.9, (1.804, 46.58)),
        (308.197, 0.3, None),
        (98.552, 8.7, (1.80519, 25.46)),  # 5
        (-439.889, 1.995, None),
        (241.326, 4.52, (1.69895, 30.13)),
        (102.05, 13.0, (1.618, 63.33)),
        (-133.54, 16.043, None),
        (-175.448, 2.52, (1.8061, 33.27)),  # 10
        (71.956, 9.34, (1.497, 81.54)),
        (-149.932, 0.12, None),
        (150.711, 7.96, (1.618, 63.33)),
        (-100.243, 0.12, None),
        (84.636, 3.05, (1.8061, 33.27)),  # 15
        (150.645, d16, None),
        (60.816, 3.0, (1.74, 28.3)),
        (29.686, 7.27, None),
        (-101.493, 1.65, (1.43875, 94.93)),
        (35.465, 5.82, (1.80519, 25.46)),  # 20
        (368.569, 4.19, None),
        (-47.735, 1.0, (1.7552, 27.51)),
        (-84.061, d23, None),
        (-56.657, 1.45, (1.43875, 94.93)),
        (-451.051, d25, None),  # 25
        (0.0, 2.3, None),  # 26: stop
        (562.249, 2.74, (1.62041, 60.29)),
        (-110.533, 0.12, None),
        (43.115, 4.48, (1.84139, 24.56)),
        (623.57, 0.12, None),  # 30
        (32.642, 7.16, (1.43875, 94.93)),
        (-83.689, 1.39, (1.883, 40.76)),
        (32.047, 1.51, None),
        (28.919, 12.7, (1.497, 81.54)),
        (-57.33, 0.12, None),  # 35
        (54.963, 1.21, (1.84666, 23.78)),
        (16.959, 6.2, (1.51633, 64.14)),
        (-591.089, 1.94, None),
        (-36.893, 1.21, (1.59551, 39.24)),
        (20.624, 9.77, (1.51633, 64.14)),  # 40
        (-20.624, 0.301, None),
        (-19.496, 1.1, (1.51742, 52.43)),
        (32.724, 6.23, None),
        (52.5, 4.84, (1.84139, 24.56)),
        (-103.383, 5.89, None),  # 45
        (0.0, 2.0, (1.51632, 64)),
        (0.0, 10.0, None),
        (0.0, 2.49, (1.51632, 64)),
        (0.0, 19.965, None),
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
