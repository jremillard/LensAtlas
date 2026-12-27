"""US10146032B2/example-5: zoom lens, 20 elements, 18.56 to 55.67 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, d13, d19, d21
    1: (18.56, 2.76, 0.51, 25.95, 13.93),
    2: (37.11, 2.77, 26.15, 4.6, 9.63),
    3: (55.67, 2.76, 36.64, 2.45, 1.29),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    14: (0.0747168, 2.4942517e-07, 6.1846613e-10, -5.4371231e-12, -9.3189903e-14, 1.8611123e-16, 1.0943937e-18, 1.0621243e-20, 4.2843973e-23, 7.253762e-26, 1.3502441e-27, 3.6045534e-29, 2.7454534e-33, -4.5590756e-35),
    15: (-0.16300517, -6.5515856e-07, -8.2860005e-09, -5.0901284e-10, -6.9997049e-11, -2.5111219e-12, -9.7270177e-14, 2.0028703e-14, 7.0725121e-16, 4.753054e-16, 1.6462908e-18, 1.6389779e-19, -5.0308933e-20, -1.0707688e-20),
}  # fmt: skip


def rows(d13, d19, d21):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.58193, 2.30075, (1.886531, 37.65)),  # 1
        (40.00102, 14.79694, None),
        (-77.17279, 2.99948, (1.758882, 52.05)),
        (167.85513, 0.28969, None),
        (74.10634, 6.10706, (1.570416, 41.8)),  # 5
        (248.09391, 8.262, None),
        (313.03316, 7.49957, (1.703736, 58.69)),
        (-88.77229, 3.60105, None),
        (77.54887, 2.1991, (1.891715, 30.73)),
        (40.61518, 11.0209, (1.580228, 69.93)),  # 10
        (-319.65754, 0.11984, None),
        (65.37292, 5.38751, (1.776237, 50.22)),
        (1103.8684, d13, None),
        (50.32439, 1.38, (1.80625, 40.91)),
        (20.43959, 9.1546, None),  # 15
        (-31.68883, 1.2, (1.439988, 88.59)),
        (33.69659, 4.07286, None),
        (41.18699, 4.03696, (1.592701, 35.31)),
        (-77.22259, d19, None),
        (-31.67694, 1.05, (1.496999, 81.54)),  # 20
        (-140.06771, d21, None),
        (0.0, 1.4, None),  # 22: stop
        (73.106, 3.15534, (1.846669, 23.83)),
        (-111.68902, 0.56571, None),
        (28.52079, 6.96879, (1.43875, 94.66)),  # 25
        (-36.19576, 1.10037, (2.000694, 25.46)),
        (208.32059, 10.20929, None),
        (-232.08385, 2.79753, (1.846669, 23.83)),
        (-40.45674, 2.91237, None),
        (45.95846, 1.51794, (1.882997, 40.76)),  # 30
        (21.45899, 5.60907, (1.59522, 67.73)),
        (2223.13439, 0.15227, None),
        (25.66119, 10.86053, (1.43875, 94.66)),
        (-24.93505, 1.0, (2.000694, 25.46)),
        (28.91154, 8.45114, None),  # 35
        (36.09432, 3.95847, (1.6727, 32.1)),
        (1057.04753, 0.0, None),
        (0.0, 2.3, (1.51633, 64.14)),
        (0.0, 22.719, None),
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
