"""Projection zoom lens with intermediate picture, 7 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 41
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d9, d11, d13, d15, d21, d26, d52
    1: (0.5, 29.03, 47.41, 0.5, 37.81, 2.5, 0.8, 5.0299),
    2: (15.45, 3.85, 20.23, 14.54, 34.6, 19.38, 10.5, 5.0299),
    3: (31.05, 1.66, 5.62, 14.0, 19.13, 33.61, 13.48, 5.0299),
    4: (40.81, 0.77, 7.94, 7.32, 0.5, 43.47, 17.75, 5.0299),
}


def rows(d5, d9, d11, d13, d15, d21, d26, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (90.8443, 2.501, 1.84666),  # 1
        (58.379, 13.5107, 1.62041),
        (310.3939, 0.1992, None),
        (56.3099, 6.1254, 1.83481),
        (96.5706, d5, None),  # 5
        (62.1487, 1.4998, 1.8707),
        (21.6764, 11.0763, None),
        (-88.8769, 1.2008, 1.83481),
        (42.4301, d9, None),
        (36.7887, 3.4426, 1.72825),  # 10
        (72.2324, d11, None),
        (-34.5957, 1.4089, 1.84666),
        (-47.0788, d13, None),
        (464.6296, 4.5316, 1.89286),
        (-65.4161, d15, None),  # 15
        (70.8723, 9.7271, 1.53775),
        (-30.5656, 5.8361, 1.5927),
        (-93.4641, 2.2115, None),
        (76.1116, 4.0849, 1.7725),
        (30.2214, 7.5604, 1.497),  # 20
        (-302.4634, d21, None),
        (-84.4346, 1.2074, 1.84666),
        (64.0036, 8.08, None),
        (-1176.5539, 9.4477, 1.552),
        (-28.5714, 1.2991, 1.84666),  # 25
        (-54.5486, d26, None),
        (502.6944, 5.4179, 1.72916),
        (-90.985, 8.3621, None),
        (47.7223, 6.2928, 1.7725),
        (146.0599, 75.0, None),  # 30
        (-21.3449, 2.0294, 1.6727),
        (63.6065, 1.5091, None),
        (903.8451, 5.4793, 1.83481),
        (-28.5932, 2.4693, None),
        (32.2535, 8.0913, 1.52841),  # 35
        (-45.4614, 0.2001, None),
        (22.6494, 6.8503, 1.552),
        (-62.0696, 0.1851, None),
        (-54.1317, 4.8353, 1.51742),
        (12.312, 8.6262, None),  # 40
        (0.0, 2.7763, None),
        (-11.819, 6.1855, 1.7936),
        (78.5462, 0.1, None),
        (88.2007, 5.5235, 1.497),
        (-18.3411, 0.2006, None),  # 45
        (92.5215, 5.6425, 1.497),
        (-24.0873, 26.4631, None),
        (52.71, 4.4331, 1.8919),
        (274.2597, 12.34, None),
        (0.0, 23.0, 1.51633),  # 50
        (0.0, 3.0, 1.48749),
        (0.0, d52, None),  # 52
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["image_4"] = focus(lens)
print(json.dumps(out))
