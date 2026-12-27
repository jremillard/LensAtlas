"""US8879162B2/example-12: zoom lens, 7 elements, 4.69 to 18.02 mm, f/2.93 to 6.58. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.69, 2.93, 11.31, 2.39, 2.82),
    2: (8.89, 4.16, 4.91, 7.85, 2.19),
    3: (18.02, 6.58, 0.7, 17.62, 2.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.38948e-04, -1.89877e-05, 1.53083e-07, 0.0),
    2: (-0.544, 3.37209e-04, 5.93235e-05, -1.54405e-06, 0.0),
    3: (0.0, -9.22596e-04, 0.0, 0.0, 0.0),
    4: (0.0, -8.85291e-04, -1.59274e-05, 1.8484e-07, 7.29044e-10),
    6: (-0.481, -6.76398e-04, 1.00401e-05, -1.75193e-06, 0.0),
    7: (0.0, 7.39068e-04, -1.23302e-05, 8.91419e-08, 0.0),
    12: (0.0, 9.89209e-04, -3.82046e-05, 1.19895e-06, -9.86232e-09),
    13: (0.0, 3.00631e-04, -7.68117e-05, 2.34649e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.203, 0.97, (1.5311, 55.91)),  # 1
        (5.089, 1.45, None),
        (7.582, 1.45, (1.63493, 23.9)),
        (14.339, d4, None),
        (0.0, 0.7, None),  # 5: stop
        (4.273, 1.34, (1.58313, 59.46)),
        (-13.794, 0.1, None),
        (6.82, 1.3, (1.58313, 59.38)),
        (-12.852, 0.4, (1.64769, 33.79)),
        (2.984, d10, None),  # 10
        (-111.414, 1.7, (1.5311, 55.91)),
        (-7.573, d12, None),
        (-20.0, 0.6, (1.5311, 55.91)),
        (-20.0, 0.35, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 15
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
