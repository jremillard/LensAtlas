"""Zoom lens, 8 elements, 10.57 to 30 mm, f/2.76 to 5.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d14, d15, d17
    1: (26.84096, 1.07045, 15.81175, 4.999945),
    2: (10.55391, 6.16931, 19.98355, 4.999897),
    3: (1.28586, 14.40435, 26.7213, 4.999819),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-0.9625, 2.2189e-05, 1.4059e-05, 0.0, -2.767e-07, 0.0, 1.8788e-09, 0.0, -2.5691e-11),
}  # fmt: skip


def rows(d5, d14, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (93.4396, 1.2, 1.7725),  # 1
        (10.1878, 0.12, 1.55389),
        (7.7047, 8.3448, None),
        (21.4779, 2.6543, 1.86074),
        (38.8092, d5, None),  # 5
        (32.3261, 2.0, 1.497),
        (-43.4769, 0.0618, None),
        (0.0, 0.5, None),
        (14.5431, 3.0, 1.5168),
        (-24.4746, 1.0, 1.7725),  # 10
        (42.2708, 6.8153, None),
        (32.1776, 1.0, 1.834),
        (9.1722, 3.0, 1.5168),
        (-22.8219, d14, None),
        (0.0, d15, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, d17, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
