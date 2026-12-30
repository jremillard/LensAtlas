"""Zoom lens, 9 elements, 1 to 11.4 mm, f/1.8 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d18, d20
    1: (0.16, 3.68, 1.35, 1.85, 0.1574767),
    2: (2.32, 1.53, 0.46, 2.75, 0.1508272),
    3: (3.59, 0.26, 1.35, 1.85, 0.1446306),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.2575, -0.027322, -0.0048957, -0.0047115, 0.00081345),
    18: (2.6314, 0.004412, -0.0038176, -0.012067, 0.0032148),
}  # fmt: skip


def rows(d5, d11, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (8.044, 0.2222, 1.80518),  # 1
        (4.1639, 1.0185, 1.60311),
        (-119.295, 0.037, None),
        (3.6632, 0.5556, 1.6968),
        (8.7398, d5, None),  # 5
        (4.2892, 0.0926, 1.7725),
        (0.9801, 0.6119, None),
        (-1.7759, 0.0926, 1.6968),
        (4.7096, 0.2037, None),
        (3.3715, 0.2963, 1.84666),  # 10
        (-85.1174, d11, None),
        (0.0, 0.2037, None),
        (2.676, 0.5556, 1.58313),
        (-10.0581, d14, None),
        (2.9875, 0.0926, 1.84666),  # 15
        (1.4119, 0.0696, None),
        (1.6419, 0.7222, 1.58313),
        (-3.442, d18, None),
        (0.0, 0.9815, 1.51633),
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
