"""Zoom lens, 10 elements, 5.096 to 58.771 mm, f/3.253 to 6.300. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d10, d16, d18
    1: (0.3, 14.832, 3.175, 4.535),
    2: (8.94, 6.916, 13.833, 3.895),
    3: (19.55, 2.281, 17.031, 4.518),
    4: (20.406, 1.6, 17.742, 3.922),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.22246e-06, -7.6508e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.00165912, 2.92159e-05, -1.86409e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00262854, 3.59697e-05, -3.84445e-08, 0.0, 0.0),
    8: (0.0, -0.00155353, 3.59697e-05, -3.84445e-08, 0.0, 0.0),
    12: (0.0, -0.000428096, -1.14287e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.000452974, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    17: (0.0, 4.15743e-06, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, -5.47643e-05, -1.45284e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (20.8017, 0.9, 1.92286),  # 1
        (16.6932, 3.8, 1.59201),
        (-319.77, d3, None),
        (46.1252, 0.8, 1.883),
        (6.4033, 3.4783, None),  # 5
        (311235.9057, 0.7, 1.7425),
        (7.105, 0.5292, 1.63387),
        (13.6297, 0.3, None),
        (11.934, 1.79, 1.92286),
        (22.89, d10, None),  # 10
        (0.0, -0.1, None),
        (6.2026, 3.32, 1.59201),
        (-14.1286, 0.14, None),
        (7.1625, 1.88, 1.497),
        (-10.2598, 0.39, 1.61293),  # 15
        (3.8991, d16, None),
        (63517.1399, 2.72, 1.53071),
        (-11.1448, d18, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.41, None),  # 22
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
