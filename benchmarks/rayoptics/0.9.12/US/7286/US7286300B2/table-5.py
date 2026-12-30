"""Zoom lens, 15 elements, 14.73 to 78.213 mm, f/2.887 to 4.965. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.72  # no value depends on it

POSITIONS = {  # object distance, d5, d13, d18, d21, d23, d27
    1: (1e10, 1.0, 27.079, 6.737, 2.984, 5.211, 5.257),
    2: (1e10, 8.134, 6.722, 5.767, 3.953, 7.054, 18.692),
    3: (1e10, 39.832, 1.0, 8.22, 1.5, 8.548, 29.167),
    4: (245.31, 1.0, 27.079, 6.288, 3.432, 5.211, 5.257),
    5: (243.26, 8.134, 6.722, 4.33, 5.391, 7.054, 18.692),
    6: (205.31, 39.832, 1.0, 2.559, 7.161, 8.548, 29.167),
    7: (425.31, 20.44, 1.0, 8.22, 1.5, 8.548, 48.559),
    8: (85.31, 20.44, 1.0, 2.559, 7.161, 8.548, 48.559),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.827e-05, -3.819e-08, 5.78e-11, -5.15e-14),
    14: (0.0, -3.253e-05, -3.77e-08, 3.48e-10, -7.49e-12),
    15: (0.0, 1.411e-05, 2.309e-08, -5.17e-10, 0.0),
    22: (0.0, 0.0001125, -4.59e-07, 2.68e-09, 7.51e-14),
    26: (0.0, -0.000158, 6.55e-07, -4.6e-09, 1.21e-11),
    27: (0.0, -2.9e-05, -2e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21, d23, d27):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (500.0, 1.7, 1.8467),  # 1
        (89.433, 4.558, 1.7292),
        (30368.607, 0.2, None),
        (63.257, 4.175, 1.835),
        (236.092, d5, None),  # 5
        (-893.765, 0.2, 1.5361),
        (165.419, 1.5, 1.835),
        (16.144, 7.827, None),
        (-66.815, 1.1, 1.835),
        (31.665, 5.303, 1.8467),  # 10
        (-41.056, 1.173, None),
        (-30.0, 1.1, 1.835),
        (-67.131, d13, None),
        (16.904, 3.476, 1.618),
        (-42.387, 2.5, None),  # 15
        (0.0, 3.0, None),
        (30.101, 0.9, 1.9229),
        (15.438, d18, None),
        (24.046, 4.988, 1.497),
        (-12.476, 0.9, 1.835),  # 20
        (-19.662, d21, None),
        (-18.069, 1.6, 1.8061),
        (-24.363, d23, None),
        (-11.833, 1.0, 1.7292),
        (-343.116, 0.2, None),  # 25
        (20.764, 3.7, 1.834),
        (-120.143, d27, None),
        (0.0, 1.2, 1.5168),
        (0.0, 1.62, 1.5523),
        (0.0, 1.0, None),  # 30
        (0.0, 0.5, 1.5567),
        (0.0, 1.0, None),  # 32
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
