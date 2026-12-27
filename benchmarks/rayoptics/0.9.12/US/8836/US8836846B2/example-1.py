"""US8836846B2/example-1: zoom lens, 8 elements, 16.32 to 48.5 mm, f/3.52 to 5.67. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16
    1: (16.32, 3.52, 23.669, 2.183, 5.104, 13.541496),
    2: (26.0, 4.42, 11.859, 2.932, 6.012, 19.389078),
    3: (48.5, 5.67, 1.5, 6.339, 6.104, 30.200714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.857599, 3.97783e-05, 1.08336e-07, 3.50438e-10, -6.55727e-13),
    5: (0.0, 3.89427e-06, 6.45337e-07, -1.21633e-08, 1.67533e-10),
    6: (0.0, 1.10029e-06, 6.40251e-07, -1.53082e-08, 1.70075e-10),
    11: (0.0, -2.78833e-05, 3.72244e-06, 1.0069e-08, 3.24767e-09),
    12: (0.0, 4.26809e-05, 5.96646e-06, -6.40728e-08, 5.51498e-09),
    13: (0.0, -7.54072e-04, 2.20995e-05, -3.3469e-07, 1.06944e-09),
    14: (0.0, -7.98042e-04, 2.30095e-05, -4.05698e-07, 2.27119e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.893, 1.5, (1.883, 40.8)),  # 1
        (12.257, 4.42, None),
        (18.713, 2.09, (2.00272, 19.32)),
        (29.0, d4, None),
        (12.777, 3.281, (1.59201, 67.02)),  # 5
        (-510.73, 1.0, None),
        (0.0, 0.3, None),  # 7: stop
        (9.006, 3.935, (1.497, 81.61)),
        (-18.926, 0.7, (1.83481, 42.72)),
        (8.26, 1.5, None),  # 10
        (13.209, 2.316, (1.59201, 67.02)),
        (-32.001, d12, None),
        (32.238, 0.973, (1.8208, 42.71)),
        (13.025, d14, None),
        (34.789, 1.527, (1.84666, 23.78)),  # 15
        (68.0, d16, None),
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
