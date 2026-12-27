"""US12645059B2/example-13: zoom lens, 13 elements, 16.486 to 34.373 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d13, d17, d23
    1: (16.486, 4.1, 21.587, 2.258, 0.072, 10.034),
    2: (24.351, 4.1, 9.307, 3.092, 0.862, 16.953),
    3: (34.373, 4.1, 0.266, 4.714, 2.185, 22.455),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-2.4905681, 8.0928661e-05, -3.8322221e-07, 1.2035826e-09, -1.9722083e-12, 1.0994088e-15, 0.0, 0.0),
    4: (-0.8056622, 9.9895248e-05, -2.3640572e-07, -5.7736106e-10, 8.2568096e-12, -2.04161e-14, 0.0, 0.0),
    14: (0.0, -1.0867392e-04, 6.5886311e-07, -1.3728318e-08, 1.1510409e-10, -1.2102219e-12, 0.0, 0.0),
    15: (0.0, -5.1104925e-05, 7.4247331e-07, -6.6587598e-09, 6.2154176e-12, -6.2120862e-13, 0.0, 0.0),
    16: (0.0, -5.7894315e-06, -1.3344483e-07, 2.6516087e-09, -1.6747864e-11, 3.6469622e-14, 4.4080159e-16, 3.3285194e-18),
    17: (0.0, 9.4066802e-06, -1.1796667e-07, -3.6872037e-09, 8.022516e-11, 1.623165e-13, -6.9553217e-15, 6.9693881e-17),
}  # fmt: skip


def rows(d7, d13, d17, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.314, 0.957, (1.81786, 47.23)),  # 1
        (18.61214, 4.164, None),
        (44.78912, 1.77, (1.99999, 19.38)),
        (19.23066, 9.492, None),
        (-37.62991, 1.038, (1.51673, 62.74)),  # 5
        (66.29311, 3.0, (2.00272, 19.32)),
        (-124.99412, d7, None),
        (26.35896, 2.241, (1.84924, 39.24)),
        (109.39276, 12.38, None),
        (31.17424, 4.19, (1.64075, 60.62)),  # 10
        (-17.57407, 0.8, (1.9189, 31.14)),
        (-32.69369, 1.0, None),
        (0.0, d13, None),  # 13: stop
        (-71.56806, 2.0, (1.93128, 26.99)),
        (51.05506, 0.632, None),  # 15
        (30.26086, 4.666, (1.59201, 67.02)),
        (-15.85655, d17, None),
        (-25.8176, 0.9, (1.95272, 31.31)),
        (25.20563, 0.446, None),
        (25.20563, 5.0, (1.71736, 29.5)),  # 20
        (-31.06412, 0.031, None),
        (78.25534, 1.0, (1.80633, 48.41)),
        (20.22523, d23, None),
        (-790.88944, 1.833, (1.98613, 16.48)),
        (-124.99538, 13.766, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
