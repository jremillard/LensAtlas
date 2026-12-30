"""Zoom lens, 8 elements, 6.61 to 31.73 mm, f/3.26 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d3, d7, d14, d16
    1: (0.77, 9.942, 3.15, 3.797),
    2: (2.506, 6.944, 6.765, 3.703),
    3: (6.816, 4.495, 8.635, 4.116),
    4: (9.646, 3.38, 10.09, 3.5),
    5: (12.167, 1.62, 11.932, 2.621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.95518e-05, 3.57791e-08, -1.67912e-09, 1.69933e-11),
    4: (0.0, 0.000267251, 3.47099e-06, -1.96142e-07, 2.74842e-09),
    5: (-2.442, 0.00215214, -9.21729e-06, 1.17029e-07, 1.59779e-08),
    9: (-3.649, -3.50628e-05, -0.000135947, -1.65657e-05, -3.41534e-06),
    10: (0.0, -0.000678892, 1.04973e-06, -4.11558e-05, 0.0),
    15: (-20.528, 0.000262461, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (19.078, 1.1, 1.92286),  # 1
        (14.113, 3.15, 1.58313),
        (-58.921, d3, None),
        (-18.603, 0.9, 1.8061),
        (4.824, 0.918, None),  # 5
        (6.775, 2.0, 1.92286),
        (12.917, d7, None),
        (0.0, 0.1, None),
        (5.507, 1.7, 1.58313),
        (-8.65, 0.1, None),  # 10
        (18.628, 1.9, 1.834),
        (-4.831, 0.5, 1.69895),
        (3.538, 0.8, None),
        (0.0, d14, None),
        (22.547, 2.1, 1.58313),  # 15
        (-14.889, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.54, None),  # 20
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
print(json.dumps(out))
