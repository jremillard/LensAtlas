"""Zoom lens, 14 elements, 1 to 10 mm, f/1.65 to 1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (0.25, 5.35, 2.61, 0.8178939),
    2: (3.29, 2.3, 2.02, 1.410049),
    3: (5.33, 0.27, 2.61, 0.8183121),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (9.753, -2.024e-05, 0.001009, -2.656e-05, 3.29e-05),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (12.257, 0.285, 1.80518),  # 1
        (5.953, 0.267, None),
        (7.776, 0.803, 1.497),
        (-246.325, 0.035, None),
        (5.666, 0.928, 1.6968),  # 5
        (226.941, d6, None),
        (5.144, 0.142, 1.883),
        (1.664, 0.667, None),
        (-2.6, 0.142, 1.6968),
        (2.617, 0.178, None),  # 10
        (3.115, 0.392, 1.84666),
        (-21.49, d12, None),
        (0.0, 0.267, None),
        (8.69, 0.714, 1.61293),
        (-1.618, 0.142, 1.7725),  # 15
        (-17.47, d16, None),
        (-80.048, 0.446, 1.48749),
        (-4.119, 0.026, None),
        (8.509, 0.178, 1.84666),
        (2.945, 0.714, 1.48749),  # 20
        (-11.983, 0.026, None),
        (3.435, 0.5, 1.51633),
        (-25.034, 0.714, None),
        (0.0, 0.446, 1.51633),
        (0.0, 3.571, 1.60342),  # 25
        (0.0, d26, None),  # 26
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
