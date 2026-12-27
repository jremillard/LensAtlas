"""US12748289B2/example-1: zoom lens, 11 elements, 36.046 to 67.893 mm, f/4.62 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, d7, d15, d19
    1: (36.046, 4.62, 28.056, 1.546, 7.642),
    2: (49.434, 4.78, 13.223, 2.342, 16.725),
    3: (67.893, 5.76, 3.086, 2.836, 30.61),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    11: (0.0, 1.9333299e-04, -3.2634652e-06, -1.3836702e-07, 3.141274e-08, -1.78773e-08, 1.6054978e-09, -2.495967e-11),
    12: (0.0, 2.093986e-04, -2.7452878e-06, -1.1927223e-07, 2.9002318e-08, -1.177491e-08, 6.5535125e-10, 1.0444752e-11),
}  # fmt: skip


def rows(d7, d15, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.10435, 1.15, (1.80518, 25.46)),  # 1
        (29.85137, 2.352, None),
        (52.09331, 1.0, (1.58313, 59.46)),
        (22.56329, 7.149, None),
        (0.0, 0.96, (1.48749, 70.39)),  # 5
        (22.9374, 5.04, (1.91083, 35.26)),
        (101.46452, d7, None),
        (0.0, 0.8, None),  # 8: stop
        (18.96999, 7.0, (1.497, 81.61)),
        (-38.73407, 3.487, None),  # 10
        (-14.21597, 1.89, (1.58313, 59.46)),
        (-28.12065, 1.5, None),
        (-70.09062, 0.86, (1.51741, 52.16)),
        (16.7278, 6.17, (1.497, 81.61)),
        (-16.7278, d15, None),  # 15
        (36.63948, 0.85, (1.6779, 55.56)),
        (22.7234, 12.5, None),
        (-20.61508, 0.85, (1.64769, 33.84)),
        (-41.33431, d19, None),
        (0.0, 6.04, (1.58144, 40.75)),  # 20
        (-68.1929, 19.092, None),
        (0.0, 2.85, (1.5168, 64.2)),
        (0.0, 1.122, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
print(json.dumps(out))
