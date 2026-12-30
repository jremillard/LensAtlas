"""Zoom lens, 9 elements, 4.1334 to 11.8989 mm, f/2.8582 to 4.1904. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (1.00056, 8.37987, 4.98567, 1.27783, 1.19857, 0.89975),
    2: (4.56699, 4.80614, 2.71479, 3.57887, 1.19668, 0.87083),
    3: (8.48067, 0.89962, 0.9993, 5.26459, 1.19838, 0.89958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00096662, -1.0249e-05, 1.0646e-07),
    3: (0.0, -0.00044695, 1.3112e-06, 5.2291e-09),
    5: (0.0, 0.00022884, 4.8469e-06, -5.9453e-07),
    6: (0.0, 3.2939e-05, 5.5346e-05, -4.4739e-06),
    10: (0.0, -0.00084805, -2.7838e-05, -4.4218e-06),
    11: (0.0, -0.00015902, -1.8104e-05, -5.793e-07),
    17: (0.0, -0.00014952, 3.7214e-05, -2.5629e-06),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-8.7157, 9.0, 1.84666),  # 1
        (0.0, 0.15, None),
        (10.5728, 2.6, 1.8061),
        (-34.008, d4, None),
        (-24.029, 0.8, 1.7432),  # 5
        (5.1842, 0.6, None),
        (5.8548, 1.8, 1.84666),
        (11.8374, d8, None),
        (0.0, d9, None),
        (13.7347, 5.3762, 1.7432),  # 10
        (-7.8051, 0.15, None),
        (7.2012, 2.4994, 1.58913),
        (-15.3665, 0.7, 1.84666),
        (3.7167, d14, None),
        (5.5508, 1.8, 1.48749),  # 15
        (9.352, d16, None),
        (8.2297, 1.8, 1.58423),
        (0.0, 0.7, None),
        (0.0, 0.6, 1.51633),
        (0.0, d20, None),  # 20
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
