"""US12055699B2/example-1: zoom lens, 16 elements, 72.118 to 291.358 mm, f/4.11 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d23, d26
    1: (72.118, 4.11, 0.999, 13.319, 3.875, 12.94, 2.835),
    2: (144.236, 4.62, 38.238, 6.72, 13.038, 10.585, 8.681),
    3: (291.358, 5.76, 57.009, 2.224, 16.268, 3.046, 37.443),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    14: (0.0, -5.7977453e-06, 1.9069508e-07, -1.3138935e-07, 3.3398108e-08, -3.2768e-09, 7.9633108e-11, 5.24288e-12),
    15: (0.0, 7.0429674e-06, -1.6063152e-07, -6.4035922e-09, 1.7295082e-08, -2.4892221e-09, 9.8110299e-11, 3.7353005e-12),
}  # fmt: skip


def rows(d5, d12, d18, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (206.29219, 2.0, (1.91082, 35.25)),  # 1
        (92.611, 6.29, (1.48749, 70.42)),
        (-348.39649, 0.1, None),
        (72.85426, 5.25, (1.497, 81.59)),
        (401.19231, d5, None),  # 5
        (61.7521, 3.47, (1.48749, 70.39)),
        (0.0, 14.951, None),
        (0.0, 1.01, (1.7859, 44.17)),
        (15.633, 3.16, (1.92286, 20.89)),
        (26.73519, 2.931, None),  # 10
        (-31.18271, 1.0, (1.91082, 35.25)),
        (-221.1409, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (20.3805, 4.15, (1.58313, 59.38)),
        (211.70314, 8.09, None),  # 15
        (199.40281, 1.0, (1.83481, 42.73)),
        (16.508, 5.48, (1.497, 81.61)),
        (-32.80289, d18, None),
        (32.74333, 2.58, (1.83481, 42.73)),
        (0.0, 1.567, None),  # 20
        (-23.09227, 1.43, (1.7847, 26.27)),
        (71.407, 3.75, (1.738, 32.33)),
        (-23.27688, d23, None),
        (-92.91465, 2.38, (1.92119, 23.96)),
        (-26.32, 1.01, (1.788, 47.52)),  # 25
        (26.32, d26, None),
        (-109.91337, 3.19, (1.58144, 40.75)),
        (-38.02918, 26.31, None),
        (0.0, 2.85, (1.54763, 54.98)),
        (0.0, 1.139, None),  # 30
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
print(json.dumps(out))
