"""US9013805B2/example-3: zoom lens, 18 elements, 18.385 to 229.809 mm, f/3.6 to 6.17. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d23, d32, d34
    1: (18.385, 3.6, 0.985, 42.441, 12.593, 35.488, 1.981784),
    2: (65.0, 5.24, 31.799, 18.496, 6.593, 66.201, 1.918723),
    3: (229.809, 6.17, 59.36, 4.134, 3.931, 79.5, 1.756576),
}

ASPHERES = {  # surface: K, A3, A4, ... A14
    8: (0.764535, 0.0, 1.957169e-06, 0.0, -8.92124e-09, 0.0, 1.686878e-11, 0.0, -1.06979e-13, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, -7.195923e-06, 1.070158e-05, -6.198711e-07, 2.888658e-08, 2.670777e-09, -8.141022e-11, -1.820318e-11, 4.796126e-13, -4.175276e-16, 6.342098e-17, 1.754873e-17, 2.97232e-18),
    24: (0.0, 2.236705e-05, -1.776548e-05, -3.149785e-07, 1.876768e-07, -2.501277e-08, 1.241331e-09, -2.966371e-13, -1.372799e-12, 5.242066e-17, 1.419155e-17, 2.199322e-18, 2.865316e-19),
    25: (0.0, 1.185579e-05, 7.958105e-07, 2.118512e-08, -1.482869e-10, -6.826456e-11, -5.703966e-12, -2.853328e-13, -3.482091e-16, -5.069244e-17, -1.043932e-17, -1.502037e-18, -1.882785e-19),
    31: (0.0, -1.209848e-05, -3.809315e-07, -3.235235e-07, -4.32577e-09, 2.597798e-09, 7.572367e-11, -2.605879e-11, 1.078258e-12, -3.590703e-16, -3.359211e-17, -3.043885e-18, -2.673346e-19),
}  # fmt: skip


def rows(d5, d13, d23, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.6974, 1.65, (1.84661, 23.9)),  # 1
        (61.7347, 9.55, (1.497, 81.5)),
        (-5133.9179, 0.2, None),
        (68.6955, 5.23, (1.618, 63.3)),
        (179.4834, d5, None),  # 5
        (144.7642, 1.25, (1.883, 40.8)),
        (17.9613, 8.378, None),
        (-55.8339, 0.2, (1.52771, 41.8)),
        (-53.4133, 1.0, (1.788, 47.4)),
        (63.1509, 0.812, None),  # 10
        (36.1905, 6.074, (1.80809, 22.8)),
        (-38.8313, 1.0, (1.83481, 42.7)),
        (106.5971, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (33.3611, 3.452, (1.58267, 46.4)),  # 15
        (-51.1306, 0.825, None),
        (28.6454, 4.234, (1.497, 81.5)),
        (-31.6785, 1.0, (1.90366, 31.3)),
        (189.5823, 2.505, None),
        (-64.4198, 1.5, (1.80348, 40.4)),  # 20
        (24.3979, 0.958, None),
        (26.8149, 2.507, (1.84661, 23.9)),
        (65.7196, d23, None),
        (48.9729, 5.158, (1.5156, 63.1)),
        (-43.4749, 1.228, None),  # 25
        (46.7103, 0.9, (1.84661, 23.9)),
        (23.2993, 5.972, (1.5168, 64.2)),
        (-50.1075, 1.5, None),
        (-220.7248, 2.842, (1.84661, 23.9)),
        (-35.1067, 0.5, None),  # 30
        (-38.7551, 1.5, (1.80348, 40.4)),
        (52.8217, d32, None),
        (0.0, 3.7, (1.5168, 64.2)),
        (0.0, d34, None),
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
