"""Zoom lens, 12 elements, 4.37 to 51.42 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d23
    1: (0.94, 26.18, 6.38, 3.5, 5.63),
    2: (18.37, 8.75, 2.43, 3.56, 9.52),
    3: (24.59, 2.53, 2.24, 6.11, 7.16),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.827323, 5.43055e-06, 1.08902e-07, -9.01539e-10),
    19: (-0.221028, -3.76064e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (58.332, 1.35, 1.84666),  # 1
        (30.014, 5.95, 1.60311),
        (-346.123, 0.18, None),
        (26.455, 3.41, 1.6968),
        (73.102, d5, None),  # 5
        (111.783, 0.7, 1.883),
        (7.319, 3.18, None),
        (-40.681, 0.6, 1.8061),
        (32.642, 1.21, None),
        (-24.8, 0.6, 1.804),  # 10
        (233.561, 0.1, None),
        (23.74, 1.93, 1.92286),
        (-44.341, d13, None),
        (0.0, d14, None),
        (9.606, 3.09, 1.58313),  # 15
        (-108.88, 4.17, None),
        (40.285, 0.6, 1.80518),
        (8.806, 0.61, None),
        (17.286, 2.1, 1.58313),
        (-122.311, d20, None),  # 20
        (12.947, 3.06, 1.6968),
        (-23.084, 1.0, 1.84666),
        (-168.951, d23, None),
        (0.0, 0.31, 1.544),
        (0.0, 1.0, 1.514),  # 25
        (0.0, 0.26, 1.544),
        (0.0, 0.31, 1.544),
        (0.0, 1.15, None),
        (0.0, 0.5, 1.49),
        (0.0, 0.48, None),  # 30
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
