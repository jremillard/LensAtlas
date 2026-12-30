"""Zoom lens, 15 elements, 1 to 9.63 mm, f/2.88 to 3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21, d28
    1: (0.13, 4.71, 0.38, 1.83, 0.852419),
    2: (3.62, 1.22, 1.59, 0.61, 0.868231),
    3: (4.61, 0.24, 1.09, 1.28, 0.693988),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-2.65597, -0.0137784, 0.0140206, -0.0228026),
    23: (-3.69108, 0.0120402, 0.00106619, -0.00207806),
}  # fmt: skip


def rows(d5, d12, d18, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (8.842, 0.24, 1.84666),  # 1
        (5.523, 0.87, 1.496999),
        (-69.186, 0.03, None),
        (4.752, 0.52, 1.696797),
        (11.378, d5, None),  # 5
        (6.178, 0.13, 1.804),
        (1.251, 0.8, None),
        (-3.897, 0.11, 1.696797),
        (-57.209, 0.07, None),
        (2.005, 0.48, 1.84666),  # 10
        (24.977, 0.1, 1.834),
        (2.502, d12, None),
        (0.0, 0.31, None),
        (8.36, 0.29, 1.696797),
        (-5.179, 0.11, None),  # 15
        (5.216, 0.39, 1.603112),
        (-2.212, 0.08, 1.84666),
        (-5.71, d18, None),
        (-3.16, 0.28, 1.688931),
        (-1.923, 0.09, 1.51633),  # 20
        (5.859, d21, None),
        (2.576, 0.4, 1.6935),
        (-3.132, 0.03, None),
        (4.07, 0.43, 1.48749),
        (-3.377, 0.09, 1.761821),  # 25
        (2.926, 0.44, None),
        (0.0, 0.41, 1.51633),
        (0.0, d28, None),  # 28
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
