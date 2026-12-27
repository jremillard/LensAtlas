"""US8446512B2/example-7: zoom lens, 8 elements, 14.28 to 41.13 mm, f/3.82 to 6.6. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d12, d14
    1: (14.28, 3.82, 23.99, 2.0, 5.48),
    2: (29.99, 5.48, 6.62, 8.1, 13.26),
    3: (41.13, 6.6, 2.0, 12.6, 16.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.9634e-04, 4.78249e-07, 1.00676e-07, -1.9093e-09),
    14: (1.379, 6.64542e-06, -5.1995e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.0, 1.0, (1.83481, 42.71)),  # 1
        (12.992, 5.01, None),
        (-74.501, 1.0, (1.52249, 59.84)),
        (29.977, 0.3, None),
        (19.086, 2.78, (1.84666, 23.78)),  # 5
        (40.0, d6, None),
        (0.0, 1.18, None),  # 7: stop
        (10.197, 5.0, (1.72342, 37.95)),
        (-20.0, 1.39, (1.7552, 27.51)),
        (8.061, 0.4, None),  # 10
        (9.259, 3.32, (1.7432, 49.34)),
        (102.147, d12, None),
        (211.86, 1.0, (1.52542, 55.78)),
        (17.188, d14, None),
        (159.342, 4.85, (1.51633, 64.14)),  # 15
        (-23.456, 12.64, None),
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
