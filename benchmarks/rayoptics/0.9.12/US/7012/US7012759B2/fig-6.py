"""Cinema zoom lens with an intermediate image, 34 elements, 7.257 to 900.099 mm, f/1.45 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 0.36  # no value depends on it

POSITIONS = {  # d12, d19, d26, d43, d47, d62, d66
    1: (1.0, 243.711, 1.0, 142.978, 8.255, 19.0, 5.0),
    2: (23.202, 218.457, 4.08, 142.908, 8.273, 19.0, 5.0),
    3: (72.004, 160.764, 12.979, 142.764, 8.377, 19.0, 5.0),
    4: (118.539, 96.265, 30.924, 142.76, 8.434, 19.0, 5.0),
    5: (150.121, 43.111, 52.631, 142.409, 8.54, 19.0, 5.0),
    6: (162.578, 0.5, 82.76, 140.11, 4.765, 25.16, 5.0),
    7: (162.38, 57.093, 26.357, 89.13, 3.198, 77.703, 5.0),
    8: (162.474, 0.5, 82.523, 81.86, 5.165, 83.508, 5.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.2197954, 9.0593667e-09, 1.7844857e-13, 1.5060271e-17, -9.7397917e-23),
    14: (0.704833, -3.0463508e-07, -1.1451797e-10, 3.4844023e-14, -2.2107339e-17),
    28: (-0.9252575, -1.8743376e-07, -1.056217e-09, 2.8892387e-12, -3.6671423e-15),
    42: (-0.0460624, -2.6257869e-07, -2.5945471e-10, 2.4316558e-13, -1.2995378e-16),
    45: (0.0, -1.1056187e-05, 2.860631e-08, -1.2655154e-10, 2.2826095e-13),
    50: (0.0, -1.897623e-06, 1.2489903e-09, -2.370334e-12, 3.0161146e-15),
}  # fmt: skip


def rows(d12, d19, d26, d43, d47, d62, d66):
    """Surfaces 1 to 66: radius (0 is flat), thickness, index."""
    return [
        (925.01, 10.0, 1.90135),  # 1
        (280.601, 20.595, None),
        (626.503, 19.748, 1.49699),
        (-2050.828, 0.3, None),
        (-2871.294, 12.027, 1.49699),  # 5
        (-624.468, 0.3, None),
        (266.779, 14.079, 1.49699),
        (497.283, 0.3, None),
        (351.23, 16.228, 1.49699),
        (1246.212, 0.3, None),  # 10
        (185.443, 25.083, 1.49699),
        (839.856, d12, None),
        (301.162, 5.346, 1.77249),
        (71.693, 15.36, None),
        (-3690.461, 2.0, 1.77249),  # 15
        (100.162, 27.48, None),
        (-70.544, 5.456, 1.804),
        (-3458.086, 8.858, 1.92286),
        (-125.683, d19, None),
        (-257.845, 12.063, 1.49699),  # 20
        (-78.411, 0.127, None),
        (149.706, 13.001, 1.49699),
        (-98.095, 2.0, 1.80349),
        (-266.962, 0.1, None),
        (114.669, 6.712, 1.49699),  # 25
        (485.498, d26, None),
        (0.0, 24.165, None),
        (-41.96, 2.0, 1.60311),
        (40.078, 31.156, 1.69894),
        (83.406, 12.225, None),  # 30
        (-64.844, 2.59, 1.60311),
        (912.611, 13.001, 1.69894),
        (-52.224, 24.076, None),
        (99.845, 2.313, 1.49699),
        (167.386, 15.0, None),  # 35
        (155.608, 14.122, 1.49699),
        (-47.886, 9.568, 1.87399),
        (-67.571, 0.018, None),
        (381.504, 2.0, 1.87399),
        (49.653, 11.59, 1.43875),  # 40
        (-583.112, 43.97, None),
        (50.132, 14.235, 1.43875),
        (482.784, d43, None),
        (-23.147, 2.0, 1.691),
        (32.021, 1.889, None),  # 45
        (52.655, 21.412, 1.84666),
        (-380.467, d47, None),
        (102.416, 11.302, 1.49699),
        (-50.958, 0.405, None),
        (34.098, 13.134, 1.49699),  # 50
        (43.222, 1.521, None),
        (58.738, 10.784, 1.49699),
        (-35.052, 2.0, 1.74319),
        (43.422, 1.334, None),
        (57.389, 10.079, 1.49699),  # 55
        (-38.685, 0.658, None),
        (-35.272, 3.772, 1.78472),
        (-56.94, 0.5, None),
        (166.529, 4.833, 1.691),
        (-100.192, 0.25, None),  # 60
        (83.273, 5.608, 1.691),
        (808.144, d62, None),
        (0.0, 13.2, 1.5168),
        (0.0, 2.0, None),
        (0.0, 33.0, 1.60859),  # 65
        (0.0, d66, None),  # 66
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
print(json.dumps(out))
