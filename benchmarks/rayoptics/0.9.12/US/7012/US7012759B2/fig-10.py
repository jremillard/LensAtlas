"""Cinema zoom lens with an intermediate image, 39 elements, 7.227 to 2065.045 mm, f/1.949 to 16.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.36  # no value depends on it

POSITIONS = {  # object distance, d3, d5, d11, d18, d25, d32, d51, d57, d84
    1: (1e10, 19.882, 5.69, 71.522, 1.35, 319.66, 9.625, 1.498, 63.257, 0.0),
    2: (1e10, 19.882, 5.69, 71.522, 26.428, 292.522, 11.684, 1.498, 63.257, 0.0),
    3: (5322.63, 49.699, 10.88, 36.516, 67.051, 247.857, 15.727, 1.498, 63.257, 0.0),
    4: (2499.896, 78.333, 15.384, 3.376, 110.745, 197.854, 22.036, 1.498, 63.257, 0.0),
    5: (1e10, 19.882, 5.69, 71.522, 155.094, 142.79, 32.751, 1.498, 63.257, 0.0),
    6: (5322.63, 49.699, 10.879, 36.516, 189.151, 92.653, 48.83, 1.498, 63.257, 0.0),
    7: (1e10, 19.882, 5.69, 71.522, 203.856, 65.474, 61.304, 2.823, 61.933, 0.0),
    8: (5322.63, 49.699, 10.879, 36.516, 210.392, 50.046, 70.197, 4.711, 60.044, 0.0),
    9: (1e10, 19.882, 5.69, 71.522, 215.814, 33.074, 81.746, 9.572, 55.183, 0.0),
    10: (5322.63, 49.699, 10.879, 36.516, 218.877, 24.338, 87.419, 14.559, 50.196, 0.0),
    11: (1e10, 19.882, 5.69, 71.522, 223.339, 10.235, 97.063, 31.08, 33.675, 0.0),
    12: (1e10, 19.882, 5.69, 71.522, 224.98, 1.719, 103.934, 63.536, 1.22, 0.0),
    13: (8708.002, 38.428, 9.057, 49.608, 224.98, 1.719, 103.934, 63.536, 1.22, 0.0),
    14: (4050.0, 57.882, 12.294, 26.917, 224.98, 1.719, 103.934, 63.536, 1.22, 0.0),
    15: (2499.896, 78.333, 15.384, 3.376, 224.98, 1.719, 103.934, 63.536, 1.22, 0.0),
    16: (5322.63, 49.699, 10.879, 36.516, 223.339, 10.235, 97.063, 31.08, 33.675, 0.0),
    17: (2499.896, 78.333, 15.384, 3.376, 223.339, 10.235, 97.063, 31.08, 33.675, 0.0),
    18: (2499.896, 78.333, 15.384, 3.376, 1.35, 319.66, 9.625, 1.498, 63.257, 0.0),
    19: (2499.896, 78.333, 15.384, 3.376, 203.856, 65.474, 61.304, 2.823, 61.933, 0.0),
    20: (2499.896, 78.333, 15.384, 3.376, 215.814, 33.074, 81.746, 9.572, 55.183, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.356403, -8.06827e-07, -2.15109e-10, -6.36649e-14, -3.89379e-18),
    34: (0.430479, 9.57697e-07, 1.31318e-09, -1.45592e-12, 3.19536e-15),
}  # fmt: skip


def rows(d3, d5, d11, d18, d25, d32, d51, d57, d84):
    """Surfaces 1 to 84: radius (0 is flat), thickness, index."""
    return [
        (0.0, 50.0, None),  # 1
        (-553.385, 5.2, 1.69348),
        (436.73, d3, None),
        (-1545.91, 4.9, 1.80518),
        (682.341, d5, None),  # 5
        (1644.762, 19.482, 1.456),
        (-467.261, 0.73, None),
        (-2000.0, 0.0, None),
        (4000.0, 0.0, None),
        (1463.863, 12.601, 1.497),  # 10
        (-1094.948, d11, None),
        (1092.461, 20.386, 1.497),
        (-480.155, 0.73, None),
        (362.425, 21.232, 1.497),
        (-14624.0, 0.73, None),  # 15
        (181.063, 24.15, 1.43875),
        (477.885, 0.0, None),
        (324.818, d18, None),
        (208.678, 3.12, 1.7725),
        (40.147, 6.111, None),  # 20
        (67.136, 3.15, 1.816),
        (56.87, 14.527, None),
        (-98.69, 2.73, 1.7725),
        (90.992, 12.506, 1.84666),
        (-174.619, d25, None),  # 25
        (764.771, 14.926, 1.456),
        (-66.842, 0.4, None),
        (133.738, 17.704, 1.497),
        (-69.988, 3.1, 1.801),
        (-1580.221, 0.4, None),  # 30
        (65.214, 9.613, 1.51742),
        (129.561, d32, None),
        (0.0, 8.811, None),
        (-36.392, 2.044, 1.60311),
        (-425.016, 6.131, None),  # 35
        (-43.308, 5.233, 1.84666),
        (-33.861, 0.2, None),
        (47.203, 13.98, 1.497),
        (-41.565, 2.4, 1.801),
        (-56.845, 0.2, None),  # 40
        (-109.533, 1.95, 1.80437),
        (31.532, 10.159, 1.497),
        (-173.403, 45.721, None),
        (47.891, 4.513, 1.8061),
        (-2514.287, 41.843, None),  # 45
        (-23.807, 9.483, 1.816),
        (-24.61, 12.719, None),
        (61.223, 3.114, 1.497),
        (-45.071, 0.15, None),
        (24.918, 3.242, 1.61404),  # 50
        (-516.606, d51, None),
        (-72.073, 1.059, 1.651),
        (23.513, 2.783, None),
        (-18.951, 0.9, 1.816),
        (-57.174, 1.347, None),  # 55
        (-21.15, 21.292, 1.834),
        (-31.181, d57, None),
        (-138.459, 4.401, 1.56872),
        (-75.648, 0.3, None),
        (606.713, 5.842, 1.497),  # 60
        (-96.488, 0.3, None),
        (113.288, 7.382, 1.497),
        (-97.742, 2.5, 1.80518),
        (-366.723, 0.3, None),
        (400.0, 0.0, None),  # 65
        (38.76, 8.585, 1.456),
        (269.438, 5.901, None),
        (115.0, 0.45, None),
        (94.072, 1.77, 1.651),
        (35.982, 7.0, None),  # 70
        (-90.502, 2.01, 1.71298),
        (29.972, 6.15, 1.84666),
        (82.308, 2.725, None),
        (79.0, 9.67, None),
        (76.232, 6.1, 1.618),  # 75
        (-75.003, 0.761, None),
        (45.42, 7.17, 1.4875),
        (-45.317, 1.5, 1.84666),
        (348.342, 18.544, None),
        (0.0, 13.2, 1.51632),  # 80
        (0.0, 2.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 0.0, None),
        (0.0, d84, None),  # 84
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table)
out["f_6"] = focal_length(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table)
out["f_8"] = focal_length(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table)
out["f_9"] = focal_length(lens)
out["bf_9"] = focus(lens)
distance, *spaces = POSITIONS[10]
table = rows(*spaces)
lens = build(table)
out["f_10"] = focal_length(lens)
distance, *spaces = POSITIONS[11]
table = rows(*spaces)
lens = build(table)
out["f_11"] = focal_length(lens)
out["bf_11"] = focus(lens)
distance, *spaces = POSITIONS[18]
table = rows(*spaces)
lens = build(table)
out["f_18"] = focal_length(lens)
distance, *spaces = POSITIONS[19]
table = rows(*spaces)
lens = build(table)
out["f_19"] = focal_length(lens)
distance, *spaces = POSITIONS[20]
table = rows(*spaces)
lens = build(table)
out["f_20"] = focal_length(lens)
print(json.dumps(out))
