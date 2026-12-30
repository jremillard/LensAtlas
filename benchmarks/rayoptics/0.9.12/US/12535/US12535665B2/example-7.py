"""Projection zoom lens with intermediate picture, 7 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 41
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d9, d11, d13, d15, d21, d26, d30, d34, d36, d40, d47, d52
    1: (0.5, 23.46, 36.63, 0.5, 36.95, 2.9, 8.59, 75.0, 17.77, 0.2, 8.56, 23.69, 0.3538),
    2: (14.71, 4.34, 14.18, 13.54, 25.89, 20.18, 16.68, 75.0, 17.77, 0.2, 8.56, 23.69, 0.3538),
    3: (33.81, 0.99, 5.14, 11.2, 0.5, 38.77, 19.11, 75.0, 17.77, 0.2, 8.56, 23.69, 0.3538),
    4: (33.81, 0.99, 5.14, 11.2, 0.5, 38.77, 19.11, 72.13, 0.5, 2.48, 7.15, 42.96, 0.3538),
}


def rows(d5, d9, d11, d13, d15, d21, d26, d30, d34, d36, d40, d47, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (90.0009, 2.5001, 1.84666),  # 1
        (57.02, 13.2602, 1.62041),
        (291.2864, 0.2, None),
        (52.5036, 6.5065, 1.8707),
        (88.5535, d5, None),  # 5
        (62.1339, 1.501, 1.83481),
        (20.665, 10.7931, None),
        (-89.885, 1.1998, 1.83481),
        (40.4947, d9, None),
        (32.194, 3.596, 1.58913),  # 10
        (65.6658, d11, None),
        (-30.6246, 1.4965, 1.7888),
        (-40.0037, d13, None),
        (401.8731, 4.4237, 1.89286),
        (-69.2645, d15, None),  # 15
        (65.8746, 10.2649, 1.497),
        (-29.4118, 1.3107, 1.58144),
        (-74.3408, 8.7667, None),
        (77.3852, 1.5008, 1.8061),
        (29.1761, 7.9662, 1.497),  # 20
        (-176.0042, d21, None),
        (-64.3055, 1.2005, 1.80518),
        (86.2808, 6.6458, None),
        (-1401.8602, 9.4616, 1.618),
        (-29.081, 1.2009, 1.84666),  # 25
        (-59.8834, d26, None),
        (-3898.2647, 6.0144, 1.72916),
        (-77.6563, 0.2006, None),
        (51.5312, 6.1591, 1.7725),
        (129.3129, d30, None),  # 30
        (-43.0339, 7.9594, 1.6727),
        (73.1433, 1.8979, None),
        (-872.3319, 6.8223, 1.7725),
        (-33.5891, d34, None),
        (30.7353, 7.57, 1.52841),  # 35
        (-75.7566, d36, None),
        (23.5836, 7.3457, 1.62041),
        (1673.4771, 0.6658, None),
        (-130.8155, 3.3188, 1.60562),
        (12.9389, d40, None),  # 40
        (0.0, 4.6362, None),
        (-12.7808, 2.9261, 1.7495),
        (410.3897, 1.0548, None),
        (-51.2037, 5.1938, 1.59522),
        (-17.9209, 0.3658, None),  # 45
        (94.8843, 5.9392, 1.497),
        (-22.2457, d47, None),
        (33.8795, 3.7611, 1.8707),
        (63.6888, 12.34, None),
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
out["image_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["image_4"] = focus(lens)
print(json.dumps(out))
