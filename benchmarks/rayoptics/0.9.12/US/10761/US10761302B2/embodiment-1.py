"""Zoom lens, 18 elements, 24.35 to 362.58 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d16, d24, d27
    1: (2.81, 102.36, 52.42, 5.73, 26.47),
    2: (70.6, 34.57, 5.99, 26.93, 51.71),
    3: (99.66, 5.51, 5.7, 26.72, 52.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.193383, -5.59156e-07, -4.72447e-10, 3.31845e-13),
    18: (-19.1478, 1.51259e-06, -1.49681e-10, -1.55675e-14),
    27: (-1.05264, 4.89649e-07, -1.1849e-09, 2.71167e-12),
}  # fmt: skip


def rows(d7, d15, d16, d24, d27):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (595.263, 4.82, 1.9165),  # 1
        (125.244, 15.31, 1.497),
        (-1226.333, 0.44, None),
        (180.174, 7.09, 1.59522),
        (618.854, 0.44, None),  # 5
        (121.469, 9.16, 1.76385),
        (723.265, d7, None),
        (1485.495, 2.92, 1.85135),
        (30.037, 17.48, None),
        (-54.315, 2.04, 1.76385),  # 10
        (187.867, 0.44, None),
        (100.672, 9.9, 1.85478),
        (-70.683, 2.49, None),
        (-53.64, 2.04, 1.59522),
        (-127.531, d15, None),  # 15
        (0.0, d16, None),
        (45.212, 10.85, 1.85135),
        (163.325, 8.8, None),
        (101.147, 2.58, 2.001),
        (31.347, 11.87, 1.43875),  # 20
        (-76.578, 2.9, None),
        (58.186, 4.79, 1.59522),
        (-862.161, 1.75, 2.001),
        (1165.004, d24, None),
        (-163.399, 4.44, 1.95906),  # 25
        (-50.177, 1.75, 1.85135),
        (54.01, d27, None),
        (184.212, 13.81, 1.48749),
        (-52.149, 2.19, 2.00069),
        (-95.891, 4.67, None),  # 30
        (180.884, 9.19, 1.48749),
        (-95.118, 37.15, None),
        (0.0, 3.0, 1.51633),
        (0.0, 10.88, None),  # 34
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
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 32, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[31:-1])
print(json.dumps(out))
