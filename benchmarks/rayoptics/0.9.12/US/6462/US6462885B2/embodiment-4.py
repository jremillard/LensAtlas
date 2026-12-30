"""Zoom lens, 16 elements, 29.01 to 101.35 mm, f/3.77 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d24, d30
    1: (1.8, 21.08, 11.12, 38.98427),
    2: (14.59, 8.91, 9.28, 57.15874),
    3: (29.63, 1.0, 9.18, 78.55284),
}

ASPHERES = {  # surface: K, A4, A6, A8
    24: (-562.727, 1.893e-06, 3.98391e-08, -7.41272e-11),
}  # fmt: skip


def rows(d5, d13, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (126.261, 1.8, 1.84666),  # 1
        (66.94, 8.0, 1.603112),
        (-282.096, 0.15, None),
        (37.686, 3.0, 1.67),
        (46.991, d5, None),  # 5
        (33.243, 1.2, 1.873996),
        (14.216, 6.4, None),
        (-47.453, 1.0, 1.743198),
        (42.606, 0.2, None),
        (25.841, 4.2, 1.84666),  # 10
        (-62.181, 1.02, None),
        (-28.083, 1.0, 1.804),
        (-274.061, d13, None),
        (0.0, 1.0, None),
        (89.494, 0.9, 1.784723),  # 15
        (14.136, 4.0, 1.67),
        (-236.326, 0.2, None),
        (24.385, 3.3, 1.647689),
        (-46.622, 1.0, None),
        (-47.442, 2.4, 1.84666),  # 20
        (-16.552, 0.9, 1.739997),
        (-615.178, 1.8, None),
        (-58.954, 1.8, 1.740999),
        (-211.512, d24, None),
        (-30.176, 3.0, 1.548141),  # 25
        (-20.181, 0.2, None),
        (62.613, 5.0, 1.510091),
        (-33.511, 2.07, None),
        (-20.285, 1.4, 1.84666),
        (-49.47, d30, None),  # 30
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
