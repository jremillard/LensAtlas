"""Zoom lens, 7 elements, 9.1 to 18.54 mm, f/3.35 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.45  # no value depends on it

POSITIONS = {  # object distance, d4, d9, d13
    1: (1e10, 4.841, 1.161, 1.912),
    2: (1e10, 2.897, 1.856, 3.161),
    3: (1e10, 2.36, 2.278, 3.276),
    4: (1e10, 2.021, 2.62, 3.272),
    5: (1e10, 0.846, 4.497, 2.571),
    6: (800.0, 4.841, 1.261, 1.811),
    7: (800.0, 2.36, 2.481, 3.073),
    8: (800.0, 0.846, 4.904, 2.164),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.0047263, -0.00060541, 0.00022687, -3.6953e-05, 2.3785e-06, 1.4803e-07, -1.8144e-08),
    2: (0.0, -0.0013888, 0.0076824, -0.004748, 0.002725, -0.0010244, 0.00020344, -1.5345e-05),
    3: (-0.10038, -0.13672, 0.050636, -0.0079552, -0.0022241, 0.001287, -0.00021772, 1.257e-05),
    4: (-2.4788, -0.11136, 0.068988, -0.028262, 0.0071935, -0.0010107, 6.0969e-05, -6.6661e-07),
    6: (-0.047274, -0.0015142, 0.00082314, -0.00041274, 4.4239e-05, -3.6188e-06, 3.2596e-06, -1.0775e-06),
    7: (-0.26204, -0.014967, 0.068646, -0.059598, 0.027716, -0.0070771, 0.00090266, -4.2744e-05),
    8: (-0.16191, -0.0065223, 0.0639, -0.057005, 0.027439, -0.0072173, 0.00094506, -4.5173e-05),
    9: (-4.5671, 0.011906, 0.0037729, -0.0015032, -6.3714e-05, 0.00055379, -0.00022742, 2.9947e-05),
    10: (-10.42, 0.019998, -0.012575, 0.0081526, -0.0037328, 0.0010444, -0.00017068, 1.3688e-05),
    11: (-4.6698, 0.049868, -0.060096, 0.049776, -0.023936, 0.0062081, -0.00073059, 2.0169e-05),
    12: (-0.54137, 0.019974, -0.041041, 0.035232, -0.016997, 0.0045431, -0.00059853, 2.7299e-05),
    13: (6.058, -0.0032449, -0.0011085, 0.00048707, 0.00013547, -0.00021312, 7.6227e-05, -9.179e-06),
    14: (99.0, 0.0027196, -0.00057753, 0.00020808, -5.0401e-05, 3.4217e-06, 9.7236e-07, -1.5099e-07),
    15: (0.48995, 0.0030275, -0.00072961, 0.00034272, -0.00012302, 2.5833e-05, -2.8349e-06, 1.229e-07),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (8.815, 2.219, 1.66),  # 1
        (-83.754, 0.291, None),
        (3.662, 0.543, 1.566),
        (1.449, d4, None),
        (0.0, -0.276, None),  # 5
        (2.976, 1.607, 1.534),
        (-3.17, 0.057, None),
        (-3.016, 1.0, 1.639),
        (-10.924, d9, None),
        (-10.053, 0.94, 1.66),  # 10
        (5.187, 0.104, None),
        (3.404, 2.081, 1.705),
        (7.142, d13, None),
        (59.681, 1.779, 1.607),
        (-13.616, 1.0, None),  # 15
        (0.0, 0.21, 1.517),
        (0.0, 2.18, None),  # 17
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table)
out["f_7"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table)
out["f_8"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_8"] = focus(lens)
print(json.dumps(out))
