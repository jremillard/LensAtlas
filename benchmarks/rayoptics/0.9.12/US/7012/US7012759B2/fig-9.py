"""Cinema zoom lens with an intermediate image, 39 elements, 7.278 to 2092.16 mm, f/1.749 to 17.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.35  # no value depends on it

POSITIONS = {  # object distance, d3, d5, d11, d18, d25, d32, d51, d57, d84
    1: (1e10, 17.233, 3.856, 74.605, 0.2, 300.191, 1.334, 1.647, 80.778, 0.0),
    2: (5322.6, 50.424, 8.913, 36.357, 0.2, 300.191, 1.334, 1.647, 80.778, 0.0),
    3: (2499.9, 82.285, 13.211, 0.2, 0.2, 300.191, 1.334, 1.647, 80.778, 0.0),
    4: (1e10, 17.233, 3.856, 74.605, 26.07, 272.377, 3.266, 1.647, 80.778, 0.0),
    5: (1e10, 17.233, 3.856, 74.605, 64.733, 230.274, 6.708, 1.647, 80.778, 0.0),
    6: (1e10, 17.233, 3.856, 74.605, 106.272, 183.41, 12.035, 1.647, 80.778, 0.0),
    7: (1e10, 17.233, 3.856, 74.605, 148.849, 132.062, 20.806, 1.647, 80.778, 0.0),
    8: (1e10, 17.233, 3.856, 74.605, 183.007, 85.948, 32.763, 1.647, 80.778, 0.0),
    9: (1e10, 17.233, 3.856, 74.605, 201.036, 57.616, 43.065, 2.13, 80.294, 0.0),
    10: (1e10, 17.233, 3.856, 74.605, 209.783, 42.322, 49.609, 3.05, 79.375, 0.0),
    11: (1e10, 17.233, 3.856, 74.605, 216.511, 21.856, 63.17, 8.806, 73.618, 0.0),
    12: (1e10, 17.233, 3.856, 74.605, 215.851, 15.57, 70.31, 15.438, 66.987, 0.0),
    13: (1e10, 17.233, 3.856, 74.605, 211.275, 5.736, 84.68, 39.946, 42.48, 0.0),
    14: (1e10, 17.233, 3.856, 74.605, 208.261, 0.2, 93.262, 82.225, 0.2, 0.0),
    15: (8708.0, 37.759, 7.178, 50.757, 208.261, 0.2, 93.262, 82.225, 0.2, 0.0),
    16: (4050.0, 59.403, 10.305, 25.988, 208.261, 0.2, 93.262, 82.225, 0.2, 0.0),
    17: (2499.9, 82.285, 13.211, 0.2, 208.261, 0.2, 93.262, 82.225, 0.2, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.3254663, -3.6516e-07, -1.14704e-10, -5.60564e-14, -5.86283e-18),
    34: (0.348034, 1.35056e-06, 2.45307e-09, -2.82034e-12, 4.74543e-15),
}  # fmt: skip


def rows(d3, d5, d11, d18, d25, d32, d51, d57, d84):
    """Surfaces 1 to 84: radius (0 is flat), thickness, index."""
    return [
        (0.0, 50.0, None),  # 1
        (-621.758, 5.169, 1.6935),
        (457.301, d3, None),
        (-2452.883, 4.799, 1.80518),
        (599.599, d5, None),  # 5
        (911.22, 25.082, 1.45599),
        (-497.02, 0.1, None),
        (-2000.0, 0.0, None),
        (1000.0, 0.0, None),
        (2062.549, 12.736, 1.49699),  # 10
        (-1165.481, d11, None),
        (963.44, 19.74, 1.49699),
        (-560.694, 0.2, None),
        (382.994, 19.312, 1.49699),
        (-17187.18, 0.2, None),  # 15
        (191.959, 26.185, 1.43875),
        (702.85, 0.0, None),
        (324.818, d18, None),
        (130.133, 3.12, 1.77249),
        (40.551, 15.089, None),  # 20
        (87.3, 2.5, 1.77249),
        (70.26, 14.709, None),
        (-76.831, 2.73, 1.77249),
        (108.868, 11.313, 1.84666),
        (-166.114, d25, None),  # 25
        (2466.515, 12.326, 1.49699),
        (-72.273, 0.2, None),
        (114.639, 17.864, 1.49699),
        (-80.007, 3.1, 1.80099),
        (-402.245, 0.2, None),  # 30
        (56.927, 6.364, 1.48749),
        (83.1, d32, None),
        (0.0, 6.855, None),
        (-32.543, 2.0, 1.60311),
        (-178.894, 11.407, None),  # 35
        (-41.737, 3.274, 1.84666),
        (-32.963, 0.2, None),
        (49.51, 12.747, 1.49699),
        (-39.721, 2.4, 1.80099),
        (-53.729, 0.2, None),  # 40
        (-163.422, 1.85, 1.80439),
        (26.111, 9.221, 1.49699),
        (-156.748, 58.646, None),
        (44.245, 2.533, 1.80439),
        (1686.2, 39.233, None),  # 45
        (-21.116, 6.938, 1.77249),
        (-21.969, 14.095, None),
        (92.954, 2.22, 1.603),
        (-59.449, 0.2, None),
        (20.331, 2.228, 1.62229),  # 50
        (47.914, d51, None),
        (-116.378, 0.95, 1.8348),
        (34.369, 3.756, None),
        (-16.771, 0.95, 1.816),
        (-36.99, 1.142, None),  # 55
        (-21.552, 17.886, 1.78469),
        (-26.412, d57, None),
        (-293.612, 4.856, 1.60311),
        (-78.391, 0.2, None),
        (272.204, 5.642, 1.49699),  # 60
        (-126.344, 0.2, None),
        (124.541, 7.681, 1.49699),
        (-102.092, 2.5, 1.80518),
        (-874.268, 0.2, None),
        (400.0, 0.0, None),  # 65
        (38.596, 8.43, 1.45599),
        (211.91, 6.207, None),
        (0.0, 0.5, None),
        (123.725, 2.0, 1.816),
        (39.478, 7.176, None),  # 70
        (-84.356, 2.0, 1.74099),
        (36.196, 18.326, 1.84666),
        (210.724, 0.984, None),
        (0.0, 7.645, None),
        (105.952, 3.999, 1.49699),  # 75
        (-91.25, 0.2, None),
        (46.317, 5.948, 1.603),
        (-69.543, 1.5, 1.84666),
        (166.511, 22.0, None),
        (0.0, 13.2, 1.51633),  # 80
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
out["bf_6"] = focus(lens)
distance, *spaces = POSITIONS[7]
table = rows(*spaces)
lens = build(table)
out["f_7"] = focal_length(lens)
out["bf_7"] = focus(lens)
distance, *spaces = POSITIONS[8]
table = rows(*spaces)
lens = build(table)
out["f_8"] = focal_length(lens)
out["bf_8"] = focus(lens)
distance, *spaces = POSITIONS[9]
table = rows(*spaces)
lens = build(table)
out["f_9"] = focal_length(lens)
out["bf_9"] = focus(lens)
distance, *spaces = POSITIONS[10]
table = rows(*spaces)
lens = build(table)
out["f_10"] = focal_length(lens)
out["bf_10"] = focus(lens)
distance, *spaces = POSITIONS[11]
table = rows(*spaces)
lens = build(table)
out["f_11"] = focal_length(lens)
out["bf_11"] = focus(lens)
distance, *spaces = POSITIONS[12]
table = rows(*spaces)
lens = build(table)
out["f_12"] = focal_length(lens)
out["bf_12"] = focus(lens)
distance, *spaces = POSITIONS[13]
table = rows(*spaces)
lens = build(table)
out["f_13"] = focal_length(lens)
distance, *spaces = POSITIONS[14]
table = rows(*spaces)
lens = build(table)
out["f_14"] = focal_length(lens)
print(json.dumps(out))
