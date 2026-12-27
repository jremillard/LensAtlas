"""US8446512B2/example-2: zoom lens, 8 elements, 14.28 to 41.13 mm, f/3.95 to 6.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d12, d14
    1: (14.28, 3.95, 25.01, 2.19, 5.82),
    2: (29.99, 5.67, 6.74, 10.22, 11.16),
    3: (41.13, 6.83, 2.0, 16.17, 13.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 3.93771e-04, 3.02598e-06, 1.91578e-07, -6.16016e-10),
    14: (2.482, -1.04363e-06, -5.84697e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.0, 1.0, (1.83481, 42.71)),  # 1
        (13.088, 5.18, None),
        (-74.52, 1.0, (1.52249, 59.84)),
        (27.771, 0.3, None),
        (19.145, 2.95, (1.84666, 23.78)),  # 5
        (45.403, d6, None),
        (0.0, 1.18, None),  # 7: stop
        (8.99, 2.65, (1.8061, 40.92)),
        (214.397, 1.88, (1.7552, 27.51)),
        (6.938, 0.55, None),  # 10
        (7.66, 3.37, (1.52542, 55.78)),
        (52.825, d12, None),
        (100.508, 1.0, (1.52542, 55.78)),
        (19.576, d14, None),
        (886.551, 4.61, (1.51633, 64.14)),  # 15
        (-21.797, 12.64, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
