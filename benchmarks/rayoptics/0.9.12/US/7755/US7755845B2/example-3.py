"""Zoom lens, 11 elements, 3.37 to 133.14 mm, f/1.65 to 5.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.17  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.53, 26.78, 12.18, 10.95, 1.171833),
    2: (20.83, 6.48, 8.28, 14.84, 1.177038),
    3: (25.9, 1.4, 21.62, 1.5, 1.22266),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-3.259, -0.0002098, 0.0, 0.0, 0.0),
    15: (263000.0, -0.0001921, 8.548e-07, 0.0, 0.0),
    16: (-2.213, -1.787e-05, 2.311e-07, -7.668e-09, 7.3e-11),
    17: (34.54, 6.617e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (91.145, 1.7, 1.84666),  # 1
        (37.812, 5.2, 1.51633),
        (-1579.582, 0.2, None),
        (39.279, 3.76, 1.51633),
        (488.34, 0.2, None),  # 5
        (26.082, 2.87, 1.6968),
        (55.834, d7, None),
        (47.213, 0.7, 2.0006),
        (6.2, 3.49, None),
        (-20.205, 0.6, 1.6935),  # 10
        (7.195, 2.96, 1.92286),
        (63.59, d12, None),
        (0.0, 0.61, None),
        (44.069, 2.7, 1.58313),
        (2684.252, d15, None),  # 15
        (15.178, 2.7, 1.58313),
        (-57.162, 0.35, None),
        (151.323, 0.6, 1.84666),
        (13.724, 3.31, 1.60311),
        (-17.477, d20, None),  # 20
        (0.0, 0.3, 1.514),
        (0.0, 1.51, None),
        (0.0, 0.8, 1.544),
        (0.0, 0.6, None),
        (0.0, 0.7, 1.49),  # 25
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
