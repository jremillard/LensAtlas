"""Zoom lens, 12 elements, 5.1 to 69.95 mm, f/1.85 to 3.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23
    1: (1.25, 23.09, 2.56, 6.16),
    2: (19.28, 4.87, 4.56, 11.09),
    3: (28.61, 1.06, 14.49, 2.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-0.755754, 2.19064e-05, 1.16938e-06, -1.86853e-08),
    15: (-1705.32, 3.18065e-05, 9.73064e-07, -2.70362e-08),
    21: (4.30952, -0.000239083, -9.53736e-07, -1.177566e-07),
}  # fmt: skip


def rows(d5, d13, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (46.197, 1.1, 1.80518),  # 1
        (27.805, 4.11, 1.48749),
        (-639.098, 0.2, None),
        (26.373, 2.76, 1.60311),
        (87.627, d5, None),  # 5
        (68.867, 0.9, 1.883),
        (7.484, 1.92, None),
        (48.67, 0.8, 1.834),
        (15.474, 1.54, None),
        (-21.083, 0.8, 1.744),  # 10
        (152.156, 0.99, None),
        (23.465, 1.64, 1.92286),
        (-89.545, d13, None),
        (9.274, 2.63, 1.58313),
        (-288.493, 1.24, None),  # 15
        (0.0, 3.52, None),
        (78.525, 0.8, 1.84666),
        (8.159, 0.4, None),
        (11.203, 1.78, 1.804),
        (-87.259, d20, None),  # 20
        (13.924, 2.0, 1.58313),
        (-96.643, 0.7, 1.92286),
        (12233.548, d23, None),
        (0.0, 2.38, 1.51633),
        (0.0, 1.63, None),  # 25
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
