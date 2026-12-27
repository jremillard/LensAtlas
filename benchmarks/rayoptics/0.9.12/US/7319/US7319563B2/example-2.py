"""US7319563B2/example-2: zoom lens, 6 elements, 5.98 to 17.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, d4, d9, d11, d13; F/4 is assumed, no result depends on it
    1: (5.98, 4.0, 16.901, 3.859, 3.559, 0.610344),
    2: (9.74, 4.0, 7.331, 7.678, 3.358, 0.556609),
    3: (17.3, 4.0, 1.619, 15.865, 1.502, 0.589897),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.102419, -3.6605e-04, 5.76483e-07, -2.78154e-07, -8.64232e-09, 5.03171e-10, -9.58343e-12, -3.38616e-14),
    6: (-0.923698, 7.55352e-04, 2.63999e-05, -3.2799e-06, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 3.34594e-03, 2.52795e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -2.05546e-04, 2.02553e-04, -4.01632e-05, 2.85595e-06, -7.82626e-08, 0.0, 0.0),
    11: (0.0, 2.51552e-04, 8.76993e-05, -1.98769e-05, 1.12546e-06, -4.69895e-08, 3.35774e-09, -1.29542e-10),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.896, 1.5, (1.80431, 40.9)),  # 1
        (6.0, 1.433, None),
        (9.566, 2.0, (1.80518, 25.5)),
        (39.207, d4, None),  # 4: stop
        (0.0, 0.9, None),  # 5
        (4.953, 2.35, (1.80431, 40.9)),
        (-4.806, 0.5, (1.71736, 29.5)),
        (4.633, 1.0, (1.66547, 55.2)),
        (5.037, d9, None),
        (21.222, 1.3, (1.60602, 57.4)),  # 10
        (-22.956, d11, None),
        (0.0, 2.04, (1.5168, 64.2)),
        (0.0, d13, None),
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
