"""Zoom lens, 13 elements, 29.052 to 82.042 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21, d26
    1: (45.618, 0.454, 36.791993),
    2: (12.506, 5.82, 50.131226),
    3: (0.633, 10.975, 62.935475),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.454e-06, -3.294e-09, 2.869e-11, -2.486e-15),
}  # fmt: skip


def rows(d10, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (55.544, 2.0, 1.7725),  # 1
        (22.673, 6.07, None),
        (61.638, 3.0, 1.49171),
        (81.598, 1.39, None),
        (238.386, 1.7, 1.83481),  # 5
        (33.614, 2.7, None),
        (72.177, 2.02, 1.69895),
        (110.09, 0.13, None),
        (34.565, 3.68, 1.80518),
        (81.966, d10, None),  # 10
        (37.291, 3.64, 1.804),
        (243.584, 1.55, None),
        (0.0, 1.19, None),
        (24.572, 3.55, 1.6968),
        (44.859, 0.13, None),  # 15
        (23.02, 2.78, 1.62299),
        (45.65, 1.26, None),
        (204.988, 2.22, 1.84666),
        (16.611, 2.64, None),
        (67.946, 3.48, 1.72),  # 20
        (-50.125, d21, None),
        (209.186, 4.32, 1.5927),
        (-37.197, 1.44, 1.83481),
        (41.36, 2.3, None),
        (51.935, 3.18, 1.5927),  # 25
        (-118.841, d26, None),  # 26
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
