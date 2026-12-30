"""Zoom lens, 15 elements, 14.69 to 53.09 mm, f/2.85 to 3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d18, d19, d27
    1: (1.0, 7.94, 6.09, 10.45, 29.21),
    2: (16.33, 3.7, 1.37, 6.44, 39.43),
    3: (31.63, 1.46, 1.0, 1.0, 51.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -1.5917e-05, -4.1799e-08, -6.0084e-10, 9.0292e-12, -5.9555e-14),
    17: (0.0, 2.2092e-05, 6.9507e-08, -5.0225e-10, 2.0146e-12, 2.2283e-15),
    21: (0.0, 5.7666e-05, 1.9404e-08, 4.2423e-10, -5.5638e-12, 1.9633e-14),
}  # fmt: skip


def rows(d5, d13, d18, d19, d27):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (72.4777, 2.5, 1.78472),  # 1
        (43.7011, 5.84, 1.60311),
        (120.2886, 0.15, None),
        (50.8706, 4.15, 1.7725),
        (116.5737, d5, None),  # 5
        (48.0592, 1.79, 1.7725),
        (11.9943, 5.96, None),
        (402.0321, 1.3, 1.72916),
        (22.3938, 2.08, None),
        (499.9999, 1.5, 1.58213),  # 10
        (31.4025, 1.87, None),
        (32.5882, 3.64, 1.84666),
        (-56.5538, d13, None),
        (97.862, 1.0, 1.68893),
        (14.9639, 4.48, 1.51742),  # 15
        (-77.7981, 0.71, None),
        (-27.5251, 1.4, 1.58213),
        (-499.9997, d18, None),
        (0.0, d19, None),
        (18.3735, 5.94, 1.51533),  # 20
        (-516.7792, 0.28, None),
        (38.9054, 1.45, 1.741),
        (15.3846, 9.44, 1.48749),
        (-23.3077, 0.2, None),
        (-278.1573, 1.15, 1.8061),  # 25
        (17.639, 7.0, 1.48749),
        (-34.6815, d27, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.542),  # 30
        (0.0, 2.8, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.762, 1.5231),
        (0.0, 1.3189, None),  # 34
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
