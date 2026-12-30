"""Zoom lens, 21 elements, 24.7 to 68.28 mm, f/2.89 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d23, d35
    1: (2.869, 15.651, 8.317, 36.815937),
    2: (10.842, 7.28, 3.117, 50.004148),
    3: (28.691, 1.0, 0.5, 65.177837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.2935357e-05, -2.4245077e-08, 1.3473347e-10, -4.0439169e-13, 6.4586668e-16),
    33: (0.0, 1.7256069e-05, -2.5915582e-09, 1.0983191e-11, -3.8855952e-14, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (499.87, 1.8, 1.84666),  # 1
        (72.433, 0.01, 1.514),
        (72.433, 7.549, 1.83481),
        (543.957, 0.15, None),
        (51.875, 6.422, 1.83481),  # 5
        (120.44, d6, None),
        (101.813, 1.3, 1.7725),
        (16.363, 9.742, None),
        (-28.617, 1.0, 1.755),
        (75.219, 0.259, None),  # 10
        (50.587, 7.819, 1.80518),
        (-40.687, 2.355, None),
        (-20.462, 1.0, 1.7725),
        (-36.019, d14, None),
        (0.0, 1.7, None),  # 15
        (41.01, 1.0, 1.883),
        (23.512, 0.01, 1.514),
        (23.512, 8.316, 1.65844),
        (-90.909, 0.15, None),
        (116.447, 3.429, 1.83481),  # 20
        (-130.962, 1.86, None),
        (-47.713, 1.2, 1.90366),
        (-328.584, d23, None),
        (36.187, 7.84, 1.497),
        (-50.232, 0.15, None),  # 25
        (56.411, 3.716, 1.497),
        (-217.711, 1.286, None),
        (-130.474, 0.95, 1.90366),
        (59.677, 0.01, 1.514),
        (59.677, 8.271, 1.48749),  # 30
        (-23.811, 0.01, 1.514),
        (-23.811, 1.45, 1.7725),
        (236.729, 4.472, None),
        (-69.191, 3.884, 1.834),
        (-33.324, d35, None),  # 35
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
