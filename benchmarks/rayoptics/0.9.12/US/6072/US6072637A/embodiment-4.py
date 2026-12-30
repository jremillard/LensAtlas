"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (4.442, 7.0, 24.189, 6.424992),
    2: (20.099, 5.2, 10.333, 38.348278),
    3: (31.631, 1.5, 2.5, 87.588781),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -7.3453e-07, 4.1169e-09, -6.7955e-11, 3.7799e-13, -8.3384e-16),
    5: (0.0, 1.5343e-05, 7.7008e-08, 6.0256e-11, -2.8371e-12, -2.7882e-15),
    8: (0.0, 3.0088e-05, 1.1694e-07, 2.7404e-09, -1.2391e-11, -1.198e-13),
    15: (0.0, 4.2446e-06, 6.7465e-07, -1.8019e-08, 2.0833e-10, -2.1206e-13),
    17: (0.0, -2.4741e-06, -8.3493e-08, 5.5732e-09, -2.5775e-11, -1.131e-15),
    18: (0.0, -1.595e-05, -1.193e-07, 2.1416e-09, 1.5488e-11, -1.3287e-13),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (33.989, 1.6, 1.84666),  # 1
        (25.22, 0.7, None),
        (27.548, 5.0, 1.5168),
        (957.258, d4, None),
        (-49.231, 1.4, 1.805),  # 5
        (13.245, 0.5, None),
        (13.812, 4.5, 1.78472),
        (147.273, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.2, None),  # 10
        (0.0, 0.5, None),
        (24.323, 1.735, 1.84666),
        (14.525, 0.3, None),
        (14.914, 4.7, 1.51728),
        (-19.925, 0.2, None),  # 15
        (0.0, d16, None),
        (-42.343, 4.0, 1.84666),
        (-23.268, 3.6, None),
        (-14.642, 1.302, 1.67003),
        (145.338, d20, None),  # 20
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
