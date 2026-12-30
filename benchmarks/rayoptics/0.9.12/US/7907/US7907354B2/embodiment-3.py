"""Zoom lens, 15 elements, 10.51 to 107.09 mm, f/2.9 to 6.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d21, d26, d34
    1: (1.3, 20.5853, 4.5899, 3.1992, 0.492553),
    2: (14.048, 8.5728, 2.4367, 19.683, 0.484679),
    3: (28.1713, 3.7159, 1.3872, 32.9338, 0.475883),
    4: (33.1027, 1.3, 0.8, 40.726, 0.468612),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.3454, -4.5438e-05, -4.7295e-07, 1.9516e-09, -7.3608e-11),
    21: (-1.444, -0.00015896, -9.0688e-07, -1.4501e-09, -3.4217e-11),
    23: (-0.8485, 0.00012278, 1.9716e-07, -6.5204e-09, 4.3668e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (66.8584, 1.2, 1.84666),  # 1
        (43.369, 4.56, 1.497),
        (-250.2897, 0.5, None),
        (49.1404, 2.64, 1.64),
        (145.1012, d5, None),  # 5
        (574.1936, 1.0, 1.80139),
        (11.8722, 3.35, None),
        (-44.97, 0.85, 1.7725),
        (24.2316, 0.1, None),
        (20.8095, 3.35, 1.84666),  # 10
        (-28.2094, 0.45, None),
        (-21.5065, 0.85, 1.741),
        (92.5972, d13, None),
        (0.0, 0.5, None),
        (16.4245, 2.44, 1.603),  # 15
        (-40.0579, 0.11, None),
        (20.3064, 2.52, 1.497),
        (-20.4497, 1.11, 1.883),
        (31.8075, 3.73, None),
        (-9.4576, 1.0, 1.8061),  # 20
        (-12.0696, d21, None),
        (19.2728, 4.19, 1.61881),
        (-23.7232, 0.5, None),
        (19.5475, 3.29, 1.603),
        (-20.4929, 1.33, 1.7725),  # 25
        (13.6192, d26, None),
        (28.8951, 1.97, 1.497),
        (53.6399, 8.5444, None),
        (0.0, 1.0, 1.5168),
        (0.0, 1.5, None),  # 30
        (0.0, 1.87, 1.5168),
        (0.0, 0.4, None),
        (0.0, 0.7, 1.5168),
        (0.0, d34, None),  # 34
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
