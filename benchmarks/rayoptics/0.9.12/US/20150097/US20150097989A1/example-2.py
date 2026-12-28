"""US20150097989A1/example-2: zoom lens, 9 elements, 12.48 to 30.72 mm, f/3.62 to 5.84. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d13, d15, d17
    1: (12.48, 3.62286, 18.2733, 4.9675, 4.6258, 14.19915),
    2: (19.5303, 4.70493, 8.9425, 8.6184, 8.2758, 14.1992),
    3: (30.72, 5.83562, 1.7736, 16.0093, 8.3258, 14.19922),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    3: (0.0, 0.00014055, -1.58941e-06, 6.43519e-09, -1.87697e-11, 0.0),
    4: (0.586836, 0.000115112, -1.97769e-06, 6.16703e-09, -4.93618e-11, 0.0),
    8: (0.0, 3.20964e-06, 2.93568e-06, -1.57598e-07, 3.09974e-09, 0.0),
    9: (0.0, 8.54042e-05, 2.80481e-06, -1.72924e-07, 3.57409e-09, 0.0),
    14: (0.0, -0.000230192, 9.60767e-06, -1.56985e-07, 9.91907e-10, 0.0),
    15: (0.0, -0.000170128, 7.65291e-06, -8.80044e-08, -1.1946e-09, 2.87826e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.114, 0.8, (1.90366, 31.3)),  # 1
        (9.322, 5.15, None),
        (-100, 0.65, (1.80755, 40.9)),
        (29.481, 0.7, None),
        (20.44, 2.0, (1.94595, 18)),  # 5
        (79.77, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (11.888, 2.0, (1.80755, 40.9)),
        (130.072, 2.92, None),
        (97.993, 0.6, (1.90366, 31.3)),  # 10
        (7.452, 0.01, (1.56732, 42.8)),
        (7.452, 2.8, (1.59282, 68.6)),
        (-16.348, d13, None),
        (-35.245, 0.8, (1.5436, 56)),
        (18.974, d15, None),  # 15
        (38.207, 3.87, (1.618, 63.4)),
        (-38.207, d17, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
