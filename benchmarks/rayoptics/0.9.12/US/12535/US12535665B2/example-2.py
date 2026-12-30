"""Projection zoom lens with intermediate picture, 7 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 45
EPD = 0.73  # no value depends on it

POSITIONS = {  # d6, d10, d12, d14, d16, d24, d30, d56
    1: (0.5, 30.41, 41.67, 0.5, 42.57, 2.77, 0.5, 5.0281),
    2: (15.39, 5.71, 19.03, 11.77, 35.79, 21.4, 9.82, 5.0281),
    3: (31.37, 1.92, 4.87, 12.55, 19.59, 36.64, 11.98, 5.0281),
    4: (41.93, 0.51, 9.06, 5.21, 0.5, 46.5, 15.2, 5.0281),
}


def rows(d6, d10, d12, d14, d16, d24, d30, d56):
    """Surfaces 1 to 56: radius (0 is flat), thickness, index."""
    return [
        (89.454, 2.5, 1.84666),  # 1
        (57.5464, 2.0758, None),
        (58.1548, 13.2383, 1.62041),
        (320.1033, 0.1992, None),
        (58.7512, 5.6356, 1.83481),  # 5
        (101.4727, d6, None),
        (62.7378, 1.5007, 1.83481),
        (21.5537, 11.311, None),
        (-83.3731, 1.2007, 1.83481),
        (44.2474, d10, None),  # 10
        (35.0326, 3.5843, 1.673),
        (71.322, d12, None),
        (-33.2022, 3.0772, 1.85478),
        (-44.6414, d14, None),
        (600.0355, 4.383, 1.89286),  # 15
        (-67.9116, d16, None),
        (66.9181, 9.4419, 1.53775),
        (-32.1288, 0.0706, None),
        (-31.8542, 1.2991, 1.58144),
        (-96.7015, 1.4751, None),  # 20
        (73.2122, 3.0129, 1.7725),
        (28.2086, 0.1008, None),
        (27.9759, 7.615, 1.497),
        (-428.4209, d24, None),
        (-84.2644, 1.2, 1.84666),  # 25
        (65.5661, 6.7436, None),
        (-140.52, 8.6768, 1.552),
        (-25.5364, 0.2001, None),
        (-25.8088, 1.2991, 1.84666),
        (-43.3481, d30, None),  # 30
        (855.1341, 5.2435, 1.7725),
        (-86.6999, 11.195, None),
        (45.4873, 9.0009, 1.72916),
        (129.1709, 74.9991, None),
        (-21.5847, 1.2003, 1.64769),  # 35
        (74.4005, 1.7301, None),
        (-324.55, 5.3729, 1.83481),
        (-28.4232, 0.2001, None),
        (33.4416, 7.745, 1.52841),
        (-47.5825, 0.2001, None),  # 40
        (23.3837, 6.931, 1.59522),
        (-63.9069, 0.1443, None),
        (-57.6917, 5.2268, 1.51742),
        (12.7469, 9.0426, None),
        (0.0, 2.7387, None),  # 45
        (-12.1556, 6.9942, 1.801),
        (77.8571, 0.1005, None),
        (87.1522, 5.4537, 1.497),
        (-19.349, 0.2478, None),
        (95.04, 5.6136, 1.497),  # 50
        (-24.8003, 25.7657, None),
        (50.9276, 6.2213, 1.867),
        (256.8013, 12.34, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, 1.48749),  # 55
        (0.0, d56, None),  # 56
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
