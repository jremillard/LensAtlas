"""Zoom lens, 8 elements, 6.75 to 32.87 mm, f/3 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (1.1, 9.88, 2.3, 6.35),
    2: (3.63, 7.01, 2.03, 7.66),
    3: (6.06, 5.07, 3.5, 7.5),
    4: (6.96, 2.15, 4.4, 9.5),
    5: (7.77, 0.9, 13.69, 6.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.021, -1.64953e-06, -2.18106e-06, 3.97851e-08, -2.74721e-10, 0.0),
    4: (-9.819, 3.43636e-05, -2.17278e-06, 5.80156e-08, -4.92448e-10, 0.0),
    5: (-12.89, -0.000133301, -3.88146e-05, 5.02008e-06, -2.50613e-07, 4.52217e-09),
    6: (-2.045, 0.00273519, -0.000156414, 1.52452e-05, -9.82184e-07, 2.57069e-08),
    12: (-53.993, 0.0010205, -0.000134485, 9.98105e-06, 2.87707e-08, 0.0),
    14: (0.0, 0.00243305, 0.000183327, 8.10775e-06, 0.0, 0.0),
    15: (-2810.3, -0.000209125, -4.66061e-05, 2.11256e-06, -1.51596e-07, 0.0),
    16: (7.021, -0.000620436, -2.26702e-06, -1.11042e-06, -1.01627e-08, 0.0),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-207.236, 0.8, 2.00069),  # 1
        (26.58, 0.2, None),
        (12.563, 4.0, 1.7432),
        (-22.139, d4, None),
        (-10.191, 0.9, 1.7725),  # 5
        (4.658, 1.07, None),
        (7.375, 1.7, 1.92286),
        (15.578, d8, None),
        (0.0, 0.1, None),
        (4.901, 2.5, 1.72916),  # 10
        (-16.435, 0.7, 1.84666),
        (18.98, 0.57, None),
        (18.09, 1.0, 1.84666),
        (13.407, d14, None),
        (82.9, 1.9, 1.73077),  # 15
        (-29.635, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 20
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
