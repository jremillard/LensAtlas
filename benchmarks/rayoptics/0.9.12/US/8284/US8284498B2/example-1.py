"""Zoom lens, 12 elements, 4.63 to 45.45 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d13, d15, d21, d24
    1: (1.01, 22.93, 6.4, 4.6, 5.87),
    2: (16.1, 7.84, 2.56, 4.42, 9.88),
    3: (21.46, 2.48, 2.25, 6.33, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.866524, -1.99723e-06, 7.05266e-08, 6.79053e-10),
    20: (-0.41077, -2.43478e-05, 1.73933e-08, -1.14367e-11),
}  # fmt: skip


def rows(d5, d13, d15, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (53.041, 1.35, 1.84666),  # 1
        (27.668, 6.05, 1.60311),
        (-440.882, 0.18, None),
        (24.922, 3.45, 1.6968),
        (74.134, d5, None),  # 5
        (147.266, 0.7, 1.883),
        (7.285, 2.97, None),
        (-111.952, 0.6, 1.8061),
        (29.523, 1.22, None),
        (-25.404, 0.6, 1.804),  # 10
        (40.496, 0.27, None),
        (20.278, 1.94, 1.92286),
        (-54.086, d13, None),
        (0.0, 0.0, None),
        (0.0, d15, None),  # 15
        (10.402, 3.01, 1.58313),
        (-129.903, 4.39, None),
        (56.301, 0.6, 1.80518),
        (10.489, 0.59, None),
        (21.401, 2.23, 1.58313),  # 20
        (-36.073, d21, None),
        (13.79, 3.07, 1.6968),
        (-22.255, 1.1, 1.84666),
        (-236.089, d24, None),
        (0.0, 0.19, 1.544),  # 25
        (0.0, 0.26, 1.544),
        (0.0, 0.8, 1.514),
        (0.0, 0.19, 1.544),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.49),  # 30
        (0.0, 1.0, None),  # 31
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
print(json.dumps(out))
