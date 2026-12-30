"""Zoom lens, 7 elements, 28.84 to 87.45 mm, f/3.7 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d11, d13
    1: (8.08, 1.0, 2.3, 17.11, 8.298642),
    2: (10.66, 5.66, 4.19, 5.04, 37.1305),
    3: (0.8, 8.51, 8.92, 1.2, 68.120026),
}

ASPHERES = {  # surface: K, A4, A6
    8: (5.877, -7.777e-06, 6.647e-07),
    11: (-1.389, -2.774e-05, 3.946e-09),
    12: (1.037, 1.854e-05, 6.72e-08),
}  # fmt: skip


def rows(d3, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-109.72, 1.1, 1.48748),  # 1
        (24.66, 2.5, 1.72825),
        (33.81, d3, None),
        (15.87, 1.0, 1.84666),
        (14.55, 2.5, 1.48749),  # 5
        (-65.38, d6, None),
        (0.0, 1.5, None),
        (-20.9, 4.3, 1.80518),
        (-163.07, d9, None),
        (-4235.61, 4.0, 1.7725),  # 10
        (-15.55, d11, None),
        (-20.96, 1.5, 1.60311),
        (210.55, d13, None),  # 13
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
