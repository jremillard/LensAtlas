"""Zoom lens, 7 elements, 30.5 to 117 mm, f/3.27 to 12.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d14
    1: (1.0, 5.617, 13.984, 6.996),
    2: (10.563, 14.145, 5.52, 25.834),
    3: (19.517, 18.217, 0.2, 62.591),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.32946, -0.000155754, -1.24055e-06, 2.57622e-08, -4.82018e-10),
    13: (-0.28327, 4.349e-05, -3.75099e-08, 3.3148e-10, -3.16708e-12),
}  # fmt: skip


def rows(d4, d7, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-17.684, 2.0, 1.80518),  # 1
        (-48.592, 0.1, None),
        (115.032, 3.313, 1.51633),
        (-24.247, d4, None),
        (0.0, 0.8, None),  # 5
        (181.092, 5.0, 1.84666),
        (-50.066, d7, None),
        (-17.228, 5.0, 1.51633),
        (-12.792, 0.2, None),
        (-44.027, 3.28, 1.80518),  # 10
        (56.132, 4.782, 1.56883),
        (-15.554, d12, None),
        (-20.097, 1.5, 1.72916),
        (51.095, d14, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
