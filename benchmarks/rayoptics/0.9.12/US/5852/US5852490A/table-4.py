"""Lithography lens for 365 nm, NA 0.57, table 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 45
EPD = 1.0  # no value depends on it
DISTANCE = 89.65  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (555.188, 24.0, 1.61548),  # 1
    (-631.38, 0.5, None),
    (-1314.268, 15.0, 1.61265),
    (308.194, 9.512, None),
    (799.387, 36.0, 1.48858),  # 5
    (-337.323, 0.5, None),
    (392.053, 24.352, 1.61548),
    (-1296.268, 1.132, None),
    (164.687, 43.0, 1.61265),
    (132.58, 12.823, None),  # 10
    (308.675, 25.125, 1.48858),
    (-346.757, 0.538, None),
    (0.0, 11.778, 1.61548),
    (109.864, 22.886, None),
    (-245.687, 19.026, 1.61548),  # 15
    (249.948, 29.177, None),
    (-133.699, 16.906, 1.61548),
    (0.0, 1.84, None),
    (-3783.753, 28.0, 1.61265),
    (-184.592, 46.411, None),  # 20
    (-112.744, 21.759, 1.61265),
    (-170.639, 0.937, None),
    (-331.042, 29.0, 1.61548),
    (-175.469, 0.601, None),
    (-2161.494, 26.575, 1.61548),  # 25
    (-325.08, 0.5, None),
    (555.883, 26.228, 1.61548),
    (-1325.45, 0.5, None),
    (232.785, 28.012, 1.61548),
    (737.42, 0.51, None),  # 30
    (171.317, 25.0, 1.48858),
    (263.216, 4.647, None),
    (334.109, 15.0, 1.61265),
    (147.477, 6.194, None),
    (179.817, 15.874, 1.61548),  # 35
    (118.97, 31.868, None),
    (-243.708, 11.776, 1.61265),
    (295.224, 28.997, None),
    (-118.373, 15.239, 1.61265),
    (-816.863, 23.427, None),  # 40
    (-1141.486, 33.144, 1.48858),
    (-176.634, 0.5, None),
    (-891.966, 23.434, 1.48858),
    (-268.53, 10.149, None),
    (0.0, 5.0, None),  # 45
    (696.535, 41.2, 1.61548),
    (-294.506, 4.852, None),
    (-250.731, 18.0, 1.61265),
    (-506.743, 0.5, None),
    (415.632, 18.0, 1.61265),  # 50
    (267.23, 6.95, None),
    (374.561, 35.0, 1.61548),
    (-9613.854, 0.5, None),
    (264.692, 24.937, 1.48858),
    (672.783, 0.5, None),  # 55
    (160.583, 41.955, 1.48858),
    (848.012, 0.5, None),
    (121.04, 39.977, 1.48858),
    (742.443, 0.5, None),
    (888.126, 15.036, 1.61265),  # 60
    (76.259, 36.011, None),
    (82.754, 32.442, 1.61548),
    (31489.489, 1.286, None),
    (0.0, 16.135, 1.61265),
    (527.377, 21.655, None),  # 65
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
