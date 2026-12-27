"""US8643764B2/table-13: zoom lens, 10 elements, 6.05 to 23.45 mm, f/1.85 to 3.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d17, d19, d21
    1: (6.05, 1.85, 30.78, 4.5, 3.95, 2.65),
    2: (11.88, 2.32, 9.72, 10.25, 5.6, 2.65),
    3: (23.45, 3.65, 2.0, 28.52, 3.53, 2.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.898, 4.94412e-05, 5.12783e-08, -3.52831e-09, -2.6388e-12),
    8: (-0.869, 1.24216e-05, 1.18371e-06, 0.0, 0.0),
    9: (0.0, 4.55665e-05, 1.32355e-06, 0.0, 0.0),
    15: (0.0, 2.41865e-05, -8.36542e-07, 0.0, 0.0),
    20: (0.0, -1.81199e-04, 2.47633e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.308, 1.3, (1.58313, 59.38)),  # 1
        (12.456, 4.68, None),
        (-73.175, 1.2, (1.816, 46.62)),
        (12.817, 2.87, None),
        (19.872, 2.63, (2.00069, 25.46)),  # 5
        (70.108, d6, None),
        (0.0, 0.34, None),  # 7: stop
        (15.669, 1.99, (1.7432, 49.34)),
        (336.46, 0.1, None),
        (8.306, 2.54, (1.734, 51.47)),  # 10
        (16.309, 0.8, (1.76182, 26.52)),
        (6.314, 2.02, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (19.39, 2.5, (1.51633, 64.14)),
        (-14.108, 0.32, None),  # 15
        (0.0, 0.1, (1.59, 30)),
        (0.0, d17, None),
        (18.851, 2.7, (1.48749, 70.23)),
        (-36.406, d19, None),
        (-38.875, 1.0, (1.58313, 59.38)),  # 20
        (0.0, d21, None),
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
