"""Zoom lens, 10 elements, 3.88 to 49.1 mm, f/3.6 to 5.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21
    1: (0.65, 15.18, 5.42, 4.0),
    2: (0.76, 8.86, 7.42, 5.33),
    3: (2.28, 7.2, 8.72, 5.78),
    4: (16.03, 2.26, 8.76, 9.04),
    5: (21.64, 0.5, 14.65, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.0, 0.0, 2.46822e-09, -1.14897e-11),
    7: (-2.32957, 0.00270445, -3.21252e-05, 1.26503e-06, 0.0),
    13: (-3.02657, 0.000247255, 4.06654e-06, -1.78084e-06, 0.0),
    20: (3.84639, -4.80594e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (38.471, 0.85, 1.92286),  # 1
        (24.964, 2.7, 1.6968),
        (163.91, 0.15, None),
        (24.17, 1.9, 1.7725),
        (53.557, d5, None),  # 5
        (-646.504, 0.8, 1.84862),
        (4.458, 2.9, None),
        (-35.999, 0.5, 1.883),
        (17.99, 0.18, None),
        (10.616, 1.3, 1.94595),  # 10
        (110.906, d11, None),
        (0.0, -0.2, None),
        (7.706, 1.2, 1.76753),
        (-31.715, 1.85, None),
        (17.874, 0.5, 1.94595),  # 15
        (6.536, 0.66, None),
        (-32.501, 0.9, 1.497),
        (-7.036, -0.1, None),
        (0.0, d19, None),
        (16.818, 1.4, 1.55),  # 20
        (-60.312, d21, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.5, None),  # 23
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
