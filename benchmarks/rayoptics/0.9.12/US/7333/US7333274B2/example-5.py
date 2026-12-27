"""US7333274B2/example-5: zoom lens, 10 elements, 5.176 to 24.805 mm, f/2.88 to 5.15. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d11, d18, d20
    1: (5.176, 2.88, 0.8, 16.53, 5.12, 2.56),
    2: (10.986, 3.97, 6.59, 7.48, 11.35, 1.21),
    3: (24.805, 5.15, 16.5, 1.63, 17.13, 0.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.14, -3.58156e-04, 8.05105e-06, -7.18267e-07, 3.411e-08),
    14: (35.123, 3.46111e-04, 9.71315e-06, -4.529e-07, 3.024e-08),
    19: (0.0, -2.45198e-04, -2.66338e-05, 8.1248e-07, 0.0),
    20: (0.0, 5.72566e-04, -1.60688e-05, -6.28136e-10, 1.30159e-08),
}  # fmt: skip


def rows(d3, d11, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.707, 1.0, (1.92286, 20.88)),  # 1
        (18.015, 3.3, (1.83481, 42.71)),
        (60.544, d3, None),
        (57.833, 0.9, (2.0033, 28.27)),
        (8.459, 2.48, None),  # 5
        (-618.227, 0.85, (1.83481, 42.71)),
        (15.9, 2.0, None),
        (-15.536, 0.8, (1.83481, 42.71)),
        (-100.493, 0.1, None),
        (27.85, 2.2, (1.92286, 20.88)),  # 10
        (-23.473, d11, None),
        (0.0, 1.0, None),  # 12: stop
        (6.635, 2.0, (1.51633, 64.14)),
        (-54.631, 0.2, None),
        (8.049, 2.3, (1.497, 81.54)),  # 15
        (-45.221, 0.21, None),
        (10.405, 0.8, (1.84666, 23.78)),
        (3.971, d18, None),
        (-22.577, 2.3, (1.58313, 59.46)),
        (-7.318, d20, None),  # 20
        (0.0, 0.95, (1.54771, 62.84)),
        (0.0, 0.6, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.99, None),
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
