"""US8976459B2/example-5: zoom lens, 12 elements, 5.06 to 24.29 mm, f/1.62 to 2.94. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20, d22
    1: (5.06, 1.62, 0.3, 20.63, 1.2, 1.68, 3.92),
    2: (11.08, 2.13, 6.8, 7.04, 2.12, 2.46, 6.4),
    3: (24.29, 2.94, 16.0, 1.49, 12.45, 1.2, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.31263e-04, 2.485e-07, -2.76236e-08),
    12: (0.0, 7.34259e-05, 5.97819e-07, -1.52721e-08),
    18: (0.0, 1.82493e-05, 2.52488e-06, -1.36211e-07),
    21: (0.0, -3.92135e-05, -4.80291e-08, 5.71453e-08),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.874, 0.6, (1.84666, 23.78)),  # 1
        (23.0, 3.32, (1.72916, 54.68)),
        (-1623.95, d3, None),
        (160.47, 0.7, (1.883, 40.76)),
        (8.129, 4.44, None),  # 5
        (-19.449, 0.6, (1.883, 40.76)),
        (137.985, 0.2, None),
        (27.973, 1.56, (1.92286, 18.9)),
        (-57.426, d9, None),
        (0.0, 0.1, None),  # 10: stop
        (8.864, 2.18, (1.8061, 40.92)),
        (-504.359, 0.1, None),
        (9.101, 1.87, (1.883, 40.76)),
        (26.858, 0.4, (1.8081, 22.76)),
        (5.256, 1.68, None),  # 15
        (-272.485, 0.4, (1.6398, 34.46)),
        (5.823, 2.07, (1.58313, 59.38)),
        (-14.409, d18, None),
        (-20.194, 0.4, (1.58313, 59.38)),
        (-72.3, d20, None),  # 20
        (13.496, 1.9, (1.52542, 55.78)),
        (-212.583, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.5, None),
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
