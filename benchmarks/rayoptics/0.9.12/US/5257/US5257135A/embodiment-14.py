"""Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d12, d14, d16
    1: (2.0, 7.942, 7.0, 1.0, 41.97783),
    2: (15.228, 4.212, 4.0, 2.0, 51.20605),
    3: (30.283, 3.0, 1.0, 3.0, 57.9149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.7223e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.0855e-05, -4.8642e-07, -1.2234e-09, 1.0028e-11, 1.228e-13),
    9: (0.0, 2.1348e-06, -9.082e-09, -5.7728e-11, -2.8445e-13, -1.0617e-15),
    10: (0.0, 2.9328e-05, 1.1012e-07, 8.1032e-10, 1.4206e-12, -3.7911e-14),
    11: (0.0, -2.5594e-05, -2.2314e-07, -1.9274e-09, -4.8535e-12, 3.3129e-14),
    13: (0.0, -3.048e-05, -1.6447e-07, -1.0615e-09, -1.2352e-11, -9.2825e-14),
    14: (0.0, 2.6167e-05, 8.0291e-08, -1.3279e-09, -3.0354e-11, -2.6509e-13),
    15: (0.0, -3.5017e-05, -1.7316e-07, -4.9302e-09, -1.3495e-11, 7.7195e-14),
}  # fmt: skip


def rows(d5, d11, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (76.323, 1.7, 1.84666),  # 1
        (51.0, 10.0, 1.67),
        (662.273, 0.1, None),
        (33.271, 4.0, 1.7725),
        (34.614, d5, None),  # 5
        (22.72, 2.5, 1.7725),
        (11.418, 8.0, None),
        (-207.477, 2.0, 1.7725),
        (14.772, 1.566, None),
        (29.588, 2.0, 1.80518),  # 10
        (808.662, d11, None),
        (0.0, d12, None),
        (15.08, 8.0, 1.4931),
        (-18.223, d14, None),
        (41.174, 2.868, 1.84666),  # 15
        (21.225, d16, None),  # 16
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
