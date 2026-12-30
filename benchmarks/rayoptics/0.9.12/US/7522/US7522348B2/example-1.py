"""Zoom projection lens, 11 elements, 0.994 to 1.194 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d12, d19, d23
    1: (1.042, 0.661, 0.042, 0.089, -0.007208047),
    2: (0.891, 0.608, 0.127, 0.209, -0.009604763),
    3: (0.753, 0.555, 0.223, 0.302, -0.01103835),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (-2.4875708, 1.4707017, -5.7414626, 4.7837822, -1.331505, 16.3264, -32.633208, 14.725443, 7.4637088, -3.1650244, -2.0178408, 0.0073569086),
    4: (-1.1981091, 0.31760446, -9.8776861, 23.01413, -17.925391, 0.49395198, 3.1193861, 2.0634507, -1.8425242, 0.53985866, -0.18507288, -0.00027933799),
}  # fmt: skip


def rows(d4, d8, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (2.901, 0.088, 1.713),  # 1
        (1.069, 0.053, None),
        (0.479, 0.113, 1.53159),
        (0.372, d4, None),
        (-43.168, 0.141, 1.834),  # 5
        (-3.935, 0.01, None),
        (2.115, 0.226, 1.7725),
        (-7.411, d8, None),
        (-18.698, 0.049, 1.51742),
        (1.57, 0.059, None),  # 10
        (1.125, 0.219, 1.48749),
        (-2.055, d12, None),
        (1.258, 0.049, 1.713),
        (0.758, 0.287, None),
        (-0.633, 0.054, 1.7552),  # 15
        (2.35, 0.345, 1.48749),
        (-0.9, 0.01, None),
        (0.0, 0.228, 1.7725),
        (-1.577, d19, None),
        (2.591, 0.262, 1.713),  # 20
        (-3.585, 0.344, None),
        (0.0, 1.252, 1.51633),
        (0.0, d23, None),  # 23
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
