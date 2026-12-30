"""Zoom lens, 12 elements, 4.4 to 86.13 mm, f/2.85 to 5.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d15, d22, d24, d26, d28
    1: (0.7, 31.32, 3.74, 2.17, 4.31, 6.21, 0.994343),
    2: (23.51, 10.24, 1.5, 4.59, 2.92, 13.33, 0.984737),
    3: (62.17, 1.53, 1.5, 5.45, 25.85, 8.71, 1.001036),
    4: (4.61, 24.26, 2.92, 2.66, 4.31, 7.33, 1.002864),
    5: (47.46, 3.4, 1.55, 5.22, 4.92, 19.24, 0.98845),
    6: (60.69, 1.5, 1.68, 5.21, 18.74, 13.37, 0.988236),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.34841, 0.000102225, 2.58085e-07, 4.57761e-09),
    17: (33.6394, 7.5165e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (108.712, 1.6, 1.8061),  # 1
        (47.557, 4.4, 1.497),
        (3130.394, 0.2, None),
        (49.171, 3.5, 1.63854),
        (260.112, d5, None),  # 5
        (73.003, 1.0, 1.883),
        (8.761, 2.5, None),
        (24.738, 0.8, 1.883),
        (12.16, 2.7, None),
        (-26.193, 0.7, 1.83481),  # 10
        (1132.75, 0.2, None),
        (20.45, 2.0, 1.94595),
        (1069.346, d13, None),
        (0.0, 0.0, None),
        (0.0, d15, None),  # 15
        (9.088, 3.0, 1.58313),
        (-95.386, 2.26, None),
        (25.376, 0.7, 1.84666),
        (8.716, 0.5, None),
        (16.452, 2.0, 1.48749),  # 20
        (-17.657, 0.3, None),
        (0.0, d22, None),
        (103.328, 1.0, 1.48749),
        (23.001, d24, None),
        (18.25, 2.0, 1.48749),  # 25
        (202.492, d26, None),
        (0.0, 1.0, 1.51633),
        (0.0, d28, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_6"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
