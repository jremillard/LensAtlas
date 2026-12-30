"""Zoom lens, 8 elements, 5.1 to 14.86 mm, f/2.86 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d8, d14, d16, d18
    1: (0.6, 16.57, 4.32, 2.19, 1.606781),
    2: (2.5, 12.33, 4.64, 2.74, 1.604685),
    3: (5.2, 7.19, 5.15, 3.75, 1.601137),
    4: (9.94, 2.09, 7.89, 5.11, 1.609182),
    5: (10.8, 1.98, 8.92, 4.99, 1.604738),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-2.4528, 0.00071613, -6.4707e-06, -1.4291e-07),
    15: (2.8006, -0.00015527, -3.4558e-06, 2.2626e-08),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.229, 3.2, 1.51633),  # 1
        (209.706, d2, None),
        (22.982, 0.8, 1.83481),
        (7.148, 3.26, None),
        (424.55, 0.6, 1.7725),  # 5
        (10.708, 1.2, None),
        (10.706, 1.9, 1.84666),
        (26.443, d8, None),
        (0.0, 2.5, None),
        (6.681, 1.8, 1.8061),  # 10
        (-330.515, 0.2, None),
        (7.031, 1.5, 1.6968),
        (260.771, 0.5, 1.84666),
        (3.927, d14, None),
        (13.394, 1.9, 1.7433),  # 15
        (-44.584, d16, None),
        (0.0, 3.12, 1.51633),
        (0.0, d18, None),  # 18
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
