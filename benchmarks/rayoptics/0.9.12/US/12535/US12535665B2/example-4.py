"""Projection zoom lens with intermediate picture, 5 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.94  # no value depends on it

POSITIONS = {  # d5, d9, d11, d15, d21, d27, d29, d53
    1: (0.5, 20.37, 32.6, 36.41, 4.79, 22.19, 36.07, 3.8248),
    2: (14.22, 2.96, 30.42, 24.05, 33.61, 11.6, 36.07, 3.8248),
    3: (27.18, 0.9, 19.01, 7.15, 58.08, 4.54, 36.07, 3.8248),
    4: (30.06, 0.5, 16.15, 0.66, 66.32, 3.17, 36.07, 3.8248),
}


def rows(d5, d9, d11, d15, d21, d27, d29, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (91.7504, 2.4991, 1.84666),  # 1
        (64.4914, 13.8371, 1.62041),
        (433.7789, 0.1997, None),
        (56.1329, 6.1646, 1.83481),
        (92.7917, d5, None),  # 5
        (63.3307, 1.5005, 1.83481),
        (23.201, 11.935, None),
        (-102.557, 1.1991, 1.85025),
        (47.2014, d9, None),
        (34.9651, 3.2482, 1.58913),  # 10
        (50.3714, d11, None),
        (-48.8074, 4.0276, 1.72916),
        (-670.937, 0.5473, None),
        (191.5777, 6.5624, 1.89286),
        (-53.7298, d15, None),  # 15
        (79.5035, 10.5044, 1.497),
        (-36.7298, 2.1452, 1.76182),
        (-73.4271, 11.156, None),
        (66.8112, 8.9991, 1.7888),
        (28.9602, 8.1708, 1.497),  # 20
        (-261.6238, d21, None),
        (-37.2143, 1.4995, 1.84666),
        (-2054.7391, 8.8951, None),
        (-1423.7011, 6.9744, 1.497),
        (-44.0606, 0.1991, None),  # 25
        (508.8291, 5.7432, 1.62041),
        (-73.8982, d27, None),
        (40.0082, 12.0009, 1.72916),
        (71.9414, d29, None),
        (-31.604, 1.2008, 1.84666),  # 30
        (115.1271, 7.258, None),
        (-92.3744, 10.6455, 1.801),
        (-31.2974, 0.2068, None),
        (12761.8482, 4.8507, 1.62041),
        (-71.5077, 13.363, None),  # 35
        (32.404, 8.2734, 1.497),
        (-94.5146, 0.1999, None),
        (31.072, 4.7073, 1.72916),
        (187.8574, 1.0837, None),
        (-187.5688, 7.3773, 1.58144),  # 40
        (13.1493, 11.5973, None),
        (0.0, 2.6833, None),
        (-12.8299, 1.5861, 1.84666),
        (-549.8059, 0.7301, None),
        (-57.0877, 4.9314, 1.59522),  # 45
        (-17.5053, 0.2004, None),
        (221.3974, 5.4461, 1.59522),
        (-21.4349, 28.0478, None),
        (43.735, 4.758, 1.90366),
        (172.8525, 12.34, None),  # 50
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, 1.48749),
        (0.0, d53, None),  # 53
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
