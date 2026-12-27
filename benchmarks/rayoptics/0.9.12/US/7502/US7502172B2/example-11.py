"""US7502172B2/example-11: zoom lens, 8 elements, 6.5 to 24.92 mm, f/2.88 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d11, d13
    1: (6.5, 2.88, 15.16, 2.26, 2.41),
    2: (12.85, 4.36, 6.28, 8.5, 1.71),
    3: (24.92, 6.9, 1.11, 17.96, 1.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.601, 1.44022e-04, -1.15649e-05, 2.38162e-07, -1.48559e-09),
    2: (64.783, 1.37819e-04, -1.45767e-05, 2.73389e-07, -2.67809e-09),
    3: (-0.814, -1.62814e-05, -2.80654e-05, 0.0, 0.0),
    4: (27.287, 1.43091e-04, -3.59649e-05, 0.0, 0.0),
    13: (-3.476, -7.88267e-04, 2.36626e-05, -5.40533e-07, 9.37644e-09),
    14: (-708.771, -1.09477e-05, -4.94946e-05, 2.4557e-06, 0.0),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-12.632, 0.9, (1.49585, 81.29)),  # 1
        (48.824, d2, None),
        (5.846, 1.46, (1.8061, 40.92)),
        (-47.738, 0.05, None),
        (6.39, 1.03, (1.51633, 64.14)),  # 5
        (105.18, 0.05, None),
        (0.0, 0.1, None),  # 7: stop
        (89.402, 0.81, (1.788, 47.37)),
        (266.679, 0.01, (1.56384, 60.67)),
        (266.679, 0.5, (1.80518, 25.42)),  # 10
        (3.211, d11, None),
        (431.826, 2.82, (1.52542, 55.78)),
        (-6.529, d13, None),
        (29.544, 1.0, (1.52542, 55.78)),
        (-2115.094, 0.18, None),  # 15
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.2, None),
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
