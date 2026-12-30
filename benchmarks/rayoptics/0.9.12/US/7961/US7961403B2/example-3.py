"""Zoom lens, 13 elements, 5.15 to 40.03 mm, f/2.87 to 4.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24
    1: (0.9, 24.19, 11.1, 6.0, 9.66),
    2: (18.38, 8.52, 2.55, 13.74, 15.68),
    3: (36.34, 1.7, 0.9, 27.11, 7.08),
    4: (2.98, 17.48, 8.92, 8.75, 10.59),
    5: (28.34, 4.76, 0.9, 15.53, 17.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (1.62671, -0.000165451, -1.30791e-06, -2.64512e-08, -5.84379e-10),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (84.274, 2.0, 1.8061),  # 1
        (32.475, 6.2, 1.497),
        (-431.509, 0.2, None),
        (33.415, 3.6, 1.6968),
        (180.027, d5, None),  # 5
        (64.172, 1.0, 1.883),
        (11.733, 1.9, None),
        (29.308, 0.85, 1.83481),
        (9.447, 3.3, None),
        (-36.24, 0.8, 1.834),  # 10
        (57.884, 0.2, None),
        (19.186, 2.25, 1.92286),
        (-416.054, d13, None),
        (0.0, d14, None),
        (12.148, 3.0, 1.6935),  # 15
        (847.526, 3.0, None),
        (63.798, 0.9, 1.64769),
        (14.183, 0.5, None),
        (27.624, 0.7, 2.0033),
        (8.242, 2.4, 1.744),  # 20
        (-47.263, d21, None),
        (20.094, 2.7, 1.7725),
        (-15.105, 0.6, 1.8061),
        (286.339, d24, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.5, None),  # 26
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
