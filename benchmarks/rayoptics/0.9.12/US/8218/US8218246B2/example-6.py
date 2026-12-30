"""Zoom lens, 17 elements, 4.23 to 84.44 mm, f/1.66 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.21  # no value depends on it

POSITIONS = {  # d8, d16, d26, d31
    1: (0.89, 49.06, 12.95, 5.49),
    2: (11.14, 38.81, 12.06, 6.38),
    3: (17.19, 32.76, 11.43, 7.01),
    4: (35.83, 14.12, 9.15, 9.29),
    5: (42.81, 7.14, 9.39, 9.05),
    6: (47.47, 2.48, 12.77, 5.67),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (-11.7018, 0.0, 5.69177e-05, 0.0, -1.25418e-07, 0.0, 1.94051e-09, 0.0, -4.76668e-12, 0.0, 7.87486e-14),
    22: (4.27644, 2.58441e-05, 0.0, -2.30847e-06, 0.0, -2.2716e-09, 0.0, 1.69565e-10, 0.0, -1.00008e-12, 0.0),
    23: (-5.05413, 8.16476e-06, 0.0, -3.93873e-06, 0.0, 2.4764e-08, 0.0, -8.25429e-11, 0.0, 0.0, 0.0),
    27: (-0.166915, 0.0, 2.04977e-05, 0.0, -2.14663e-07, 0.0, 1.90469e-09, 0.0, 2.10665e-11, 0.0, 0.0),
    28: (-7.57115, 0.0, 3.00478e-05, 0.0, -2.02311e-07, 0.0, 2.17514e-09, 0.0, 2.12527e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d26, d31):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (307.127, 3.2, 1.84666),  # 1
        (80.73, 1.62, None),
        (103.464, 7.87, 1.59319),
        (-418.544, 0.2, None),
        (59.873, 8.61, 1.497),  # 5
        (461.724, 0.2, None),
        (53.96, 4.55, 1.83481),
        (108.675, d8, None),
        (67.704, 1.15, 2.00069),
        (10.773, 3.9, None),  # 10
        (118.914, 1.0, 1.864),
        (30.368, 2.35, None),
        (-29.183, 0.85, 1.7725),
        (34.47, 0.82, None),
        (28.05, 3.1, 1.94595),  # 15
        (-59.267, d16, None),
        (0.0, 2.73, None),
        (90.514, 0.8, 1.883),
        (19.387, 4.2, 1.84666),
        (-15.123, 0.8, 2.0033),  # 20
        (66.532, 4.75, None),
        (46.28, 3.6, 1.58313),
        (-26.723, 0.2, None),
        (-196.513, 2.0, 1.48749),
        (-34.768, 0.8, 1.80518),  # 25
        (-243.969, d26, None),
        (30.593, 3.6, 1.58313),
        (-49.603, 0.2, None),
        (90.903, 0.9, 1.92286),
        (28.594, 3.5, 1.51633),  # 30
        (-37.301, d31, None),
        (0.0, 0.8, 1.5242),
        (0.0, 2.43, 1.544),
        (0.0, 1.5, None),
        (0.0, 20.0, 1.58913),  # 35
        (0.0, 0.5, 1.49831),
        (0.0, 0.5, None),  # 37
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
