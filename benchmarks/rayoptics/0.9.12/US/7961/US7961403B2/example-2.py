"""Zoom lens, 11 elements, 5.52 to 11.27 mm, f/3.6 to 4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d23
    1: (0.6, 22.86, 1.84, 2.23, 8.36),
    2: (14.78, 7.16, 2.13, 2.09, 14.7),
    3: (23.86, 2.0, 2.82, 10.22, 8.43),
    4: (20.28, 3.74, 2.5, 3.56, 14.5),
    5: (8.1, 12.95, 1.9, 2.8, 11.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.82414, -4.18452e-05, -3.86514e-07, 2.43674e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (39.323, 1.2, 1.84666),  # 1
        (22.95, 4.5, 1.6968),
        (166.497, 0.2, None),
        (31.714, 2.5, 1.713),
        (93.247, d5, None),  # 5
        (-559.441, 1.0, 1.834),
        (6.763, 2.9, None),
        (-24.286, 0.6, 1.7725),
        (19.578, 0.2, None),
        (12.694, 1.9, 1.92286),  # 10
        (79.126, d11, None),
        (0.0, 1.75, None),
        (8.842, 1.9, 1.58313),
        (-48.359, 4.0, None),
        (28.901, 0.5, 1.84666),  # 15
        (8.059, 0.3, None),
        (16.07, 1.4, 1.51633),
        (-35.157, 1.0, None),
        (0.0, d19, None),
        (-64.639, 0.55, 1.48749),  # 20
        (-247.351, d21, None),
        (13.891, 2.0, 1.60311),
        (-1228.224, d23, None),
        (0.0, 1.0, 1.49831),
        (0.0, 0.5, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
