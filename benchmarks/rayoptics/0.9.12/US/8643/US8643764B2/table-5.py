"""US8643764B2/table-5: zoom lens, 11 elements, 6.05 to 23.46 mm, f/1.83 to 3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d17, d20
    1: (6.05, 1.83, 30.23, 4.01, 3.7),
    2: (11.89, 2.31, 9.28, 9.76, 5.84),
    3: (23.46, 3.54, 1.73, 30.27, 3.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.146, 4.02045e-05, 2.51202e-07, -1.6604e-09, -9.07767e-13),
    8: (-0.729, 2.3208e-05, 3.54887e-07, 0.0, 0.0),
    9: (0.0, 4.51977e-05, 3.40776e-07, 0.0, 0.0),
    15: (0.0, 2.11001e-05, -1.23026e-06, 0.0, 0.0),
    21: (0.0, -1.27345e-04, 1.79933e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.291, 1.3, (1.6935, 53.21)),  # 1
        (11.457, 4.65, None),
        (-91.23, 1.2, (1.883, 40.76)),
        (16.522, 2.89, None),
        (23.937, 2.5, (2.00069, 25.46)),  # 5
        (156.171, d6, None),
        (0.0, 0.34, None),  # 7: stop
        (14.471, 2.02, (1.7432, 49.34)),
        (113.908, 0.1, None),
        (8.37, 2.6, (1.7725, 49.6)),  # 10
        (16.442, 0.8, (1.7847, 26.29)),
        (6.111, 1.98, None),
        (-140.383, 0.7, (1.60342, 38.03)),
        (14.17, 2.39, (1.51633, 64.14)),
        (-17.56, 0.5, None),  # 15
        (0.0, 0.1, (1.59, 30)),
        (0.0, d17, None),
        (26.031, 2.9, (1.72916, 54.68)),
        (-19.182, 0.7, (1.7552, 27.51)),
        (-109.567, d20, None),  # 20
        (30.351, 1.5, (1.58313, 59.38)),
        (39.738, 2.94, None),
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
