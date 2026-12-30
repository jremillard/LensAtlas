"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (22.031, 48.021181),
    2: (11.882, 59.228601),
    3: (4.5, 74.625998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.2261e-05, -1.7384e-07, 3.4093e-09, -2.5439e-11, 9.5957e-14),
    3: (0.0, -0.00011918, -3.0837e-07, -3.6626e-09, -3.2097e-11, -1.5496e-14),
    4: (0.0, -9.242e-05, -6.355e-08, -3.1442e-09, -2.8788e-12, 1.4181e-13),
    5: (0.0, -2.0468e-05, 3.1399e-08, -2.227e-09, 9.0776e-12, -3.5883e-14),
    6: (0.0, -2.1932e-05, -7.2202e-08, 5.4981e-11, -1.1269e-11, 4.8293e-14),
    8: (0.0, 5.4424e-05, 1.7441e-07, 3.5623e-10, -8.4395e-13, 3.8732e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-311.598, 1.5, 1.7425),  # 1
        (21.373, 5.796, None),
        (-252.776, 4.189, 1.75),
        (-62.013, d4, None),
        (17.652, 6.964, 1.5817),  # 5
        (-93.631, 5.45, None),
        (-104.206, 5.8, 1.8335),
        (143.361, d8, None),  # 8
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
