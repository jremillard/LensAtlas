"""US8593735B2/example-4: zoom lens, 10 elements, 4.5 to 43.2 mm, f/3.05 to 6.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d16, d18, d20
    1: (4.5, 3.05, 0.25, 10.07, 2.0, 2.05, 2.27),
    2: (13.8, 5.45, 4.57, 3.97, 4.23, 8.3, 0.52),
    3: (43.2, 6.58, 15.12, 0.5, 4.96, 10.94, 0.37),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.778, 8.78697e-04, -1.49682e-05, 0.0, 0.0),
    14: (0.0, -5.53777e-05, 0.0, 0.0, 0.0),
    16: (0.0, 4.10604e-03, 3.13834e-04, 9.74974e-05, 1.16729e-06),
    20: (0.0, 7.59847e-04, 2.7766e-05, -2.2626e-06, 3.44022e-08),
}  # fmt: skip


def rows(d5, d11, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.028, 0.7, (1.84666, 23.78)),  # 1
        (16.0, 2.05, (1.6968, 55.53)),
        (48.094, 0.1, None),
        (16.538, 1.42, (1.816, 46.62)),
        (38.137, d5, None),  # 5
        (36.169, 0.3, (1.883, 40.76)),
        (4.346, 2.23, None),
        (-11.6, 0.3, (1.883, 40.76)),
        (30.688, 0.1, None),
        (11.304, 1.49, (1.92286, 18.9)),  # 10
        (-57.355, d11, None),
        (0.0, -0.2, None),  # 12: stop
        (3.697, 1.84, (1.58313, 59.38)),
        (-16.65, 0.1, None),
        (7.278, 1.42, (2.10223, 16.77)),  # 15
        (3.891, d16, None),
        (-12.0, 0.8, (1.883, 40.76)),
        (-17.664, d18, None),
        (187.382, 1.8, (1.52542, 55.78)),
        (-8.689, d20, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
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
