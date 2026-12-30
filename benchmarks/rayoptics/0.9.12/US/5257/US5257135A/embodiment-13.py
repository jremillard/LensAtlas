"""Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d18
    1: (0.89, 13.265, 3.415, 35.06046),
    2: (18.824, 7.154, 10.526, 35.06155),
    3: (35.656, 3.0, 15.68, 35.06158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.4754e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -5.7448e-06, -4.7067e-07, -1.1961e-09, 1.0254e-11, 1.2715e-13),
    10: (0.0, 3.3877e-05, 1.1068e-07, 8.2852e-10, 1.4787e-12, -3.8213e-14),
    11: (0.0, -2.5593e-05, -2.2357e-07, -2.0054e-09, -5.3249e-12, 3.1232e-14),
    13: (0.0, -3.2277e-05, -1.8024e-07, -9.5816e-10, -1.0725e-11, -7.8771e-14),
    14: (0.0, 3.2602e-05, 6.5356e-08, -1.684e-09, -3.3672e-11, -2.8847e-13),
    15: (0.0, -4.5092e-05, -2.0606e-07, -5.0083e-09, -1.3599e-11, 7.7067e-14),
    17: (0.0, -2.5638e-07, 2.0962e-09, 9.6998e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (73.684, 1.7, 1.84666),  # 1
        (51.0, 7.7, 1.67),
        (382.387, 0.1, None),
        (35.423, 4.0, 1.7725),
        (37.901, d5, None),  # 5
        (24.778, 2.5, 1.7725),
        (10.421, 7.0, None),
        (220.607, 2.0, 1.7725),
        (21.768, 1.5, None),
        (38.52, 2.0, 1.80518),  # 10
        (128.741, d11, None),
        (0.0, 1.0, None),
        (13.488, 8.0, 1.4931),
        (-20.998, 1.0, None),
        (26.171, 2.868, 1.84666),  # 15
        (16.775, d16, None),
        (16369.289, 2.0, 1.7725),
        (153.047, d18, None),  # 18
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
