"""Zoom lens, 15 elements, 9.76 to 170.79 mm, f/2.88 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.49  # no value depends on it

POSITIONS = {  # d7, d15, d16, d22, d25
    1: (1.54, 65.5, 25.17, 1.52, 2.0),
    2: (54.49, 12.56, 5.39, 8.14, 15.17),
    3: (62.4, 4.65, 5.26, 12.32, 11.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (-4.46017, 5.13497e-05, -1.68389e-07, 5.52911e-10, -1.17587e-12, -2.8529e-16),
    18: (0.0, 2.47543e-06, 1.49942e-09, -6.53645e-11, 0.0, 0.0),
    23: (0.469311, -6.13676e-06, -2.14875e-08, 1.96057e-10, -9.58646e-13, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (231.015, 2.5, 1.8061),  # 1
        (82.674, 10.01, 1.497),
        (-1180.111, 0.17, None),
        (91.547, 6.24, 1.497),
        (452.69, 0.17, None),  # 5
        (73.231, 6.35, 1.59522),
        (289.334, d7, None),
        (-552.711, 1.6, 1.95375),
        (21.189, 5.26, None),
        (-95.126, 1.0, 1.76385),  # 10
        (52.46, 3.91, None),
        (-32.874, 1.0, 1.497),
        (2392.135, 0.2, None),
        (74.524, 4.18, 1.95906),
        (-100.514, d15, None),  # 15
        (0.0, d16, None),
        (20.867, 5.02, 1.55332),
        (-138.638, 9.38, None),
        (50.486, 0.8, 1.8061),
        (17.488, 1.31, None),  # 20
        (36.921, 3.0, 1.497),
        (154.038, d22, None),
        (24.037, 5.98, 1.55332),
        (-26.572, 0.8, 1.8061),
        (-59.152, d25, None),  # 25
        (311.486, 0.8, 1.497),
        (20.348, 23.05, None),
        (19.996, 3.25, 1.497),
        (206.8, 3.0, None),
        (0.0, 3.5, 1.51633),  # 30
        (0.0, 2.02, None),  # 31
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[28:-1])
print(json.dumps(out))
