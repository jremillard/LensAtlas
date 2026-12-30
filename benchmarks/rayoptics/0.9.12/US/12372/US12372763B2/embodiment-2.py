"""Zoom lens, 33 elements, 7.2 to 133.17 mm, f/1.54 to 1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 37
EPD = 0.36  # no value depends on it

POSITIONS = {  # d17, d26, d36
    1: (5.08, 150.47, 2.15),
    2: (79.08, 62.77, 15.84),
    3: (112.22, 4.53, 40.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    28: (0.0, 2.32112e-07, 2.35378e-10, -2.9886e-13, 1.74212e-16),
}  # fmt: skip


def rows(d17, d26, d36):
    """Surfaces 1 to 63: radius (0 is flat), thickness, index."""
    return [
        (335.346, 4.7, 1.7725),  # 1
        (100.786, 37.33, None),
        (-190.279, 4.5, 1.7725),
        (3222.942, 0.15, None),
        (251.152, 10.21, 1.71736),  # 5
        (1141.804, 7.82, None),
        (-1097.861, 15.33, 1.497),
        (-157.636, 0.2, None),
        (16423.763, 4.4, 1.80518),
        (240.582, 13.15, 1.497),  # 10
        (-568.448, 37.36, None),
        (564.34, 17.16, 1.43387),
        (-171.752, 0.15, None),
        (195.384, 12.55, 1.43387),
        (-2522.933, 0.15, None),  # 15
        (126.181, 8.98, 1.618),
        (227.998, d17, None),
        (84.74, 1.5, 1.883),
        (47.202, 6.0, None),
        (-175.088, 1.5, 1.7725),  # 20
        (125.63, 5.65, None),
        (-52.258, 1.5, 1.7725),
        (1040.028, 8.71, 1.8081),
        (-38.455, 0.66, None),
        (-36.242, 1.5, 1.816),  # 25
        (-249.875, d26, None),
        (-758.136, 5.45, 1.618),
        (-99.462, 0.2, None),
        (355.782, 2.5, 1.72047),
        (65.376, 11.59, 1.618),  # 30
        (-144.731, 0.2, None),
        (213.94, 9.07, 1.60311),
        (-87.683, 2.5, 1.84666),
        (-280.74, 0.2, None),
        (128.221, 8.81, 1.62041),  # 35
        (-137.702, d36, None),
        (0.0, 3.32, None),
        (-58.03, 1.5, 1.603),
        (27.203, 3.07, 1.72047),
        (47.944, 6.04, None),  # 40
        (0.0, 17.45, 1.83481),
        (0.0, 5.41, None),
        (-44.21, 1.2, 1.816),
        (35.063, 10.43, 1.72825),
        (-32.8, 0.15, None),  # 45
        (-51.153, 6.32, 1.83481),
        (137.443, 0.15, None),
        (56.922, 13.4, 1.71736),
        (-157.402, 5.09, None),
        (-4938.972, 4.0, 1.755),  # 50
        (41.983, 10.15, 1.51823),
        (-68.541, 0.15, None),
        (-1378.843, 11.2, 1.51633),
        (-25.522, 1.4, 1.85025),
        (-105.63, 0.15, None),  # 55
        (657.299, 8.05, 1.51633),
        (-36.928, 0.99, None),
        (50.711, 8.39, 1.53996),
        (-55.709, 1.42, 1.84666),
        (-706.357, 5.0, None),  # 60
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 12.9, None),  # 63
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
# From surface 60, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[59:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 60, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[59:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 60, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[59:-1])
print(json.dumps(out))
