"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 92.999441  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (702.45609, 18.0, 1.508379),  # 1
    (292.57435, 4.352963, None),
    (546.05451, 21.169584, 1.508379),
    (-365.76054, 0.5, None),
    (324.86938, 19.817241, 1.508379),  # 5
    (-1291.26179, 0.5, None),
    (208.97191, 24.835112, 1.508379),
    (-800.15862, 0.50005, None),
    (155.87832, 18.0, 1.508379),
    (85.95118, 10.043502, None),  # 10
    (155.3762, 12.5, 1.508379),
    (97.44176, 16.116339, None),
    (-820.3025, 13.030556, 1.508379),
    (165.47092, 16.254567, None),
    (-225.33489, 14.3132, 1.508379),  # 15
    (434.81553, 17.557234, None),
    (-128.90823, 12.958496, 1.508379),
    (-1571.40742, 11.041198, None),
    (-219.83121, 18.000618, 1.508379),
    (-149.72626, 0.534009, None),  # 20
    (547.43406, 34.195779, 1.508379),
    (-221.07422, 0.500105, None),
    (1789.14029, 21.451201, 1.508379),
    (-452.08676, 0.500049, None),
    (289.17848, 32.277024, 1.508379),  # 25
    (-551.04966, 0.5, None),
    (202.53136, 26.972766, 1.508379),
    (328.68674, 1.061663, None),
    (141.36247, 18.0, 1.508379),
    (117.80701, 11.679622, None),  # 30
    (189.50028, 15.881455, 1.508379),
    (126.0803, 27.337671, None),
    (-165.54773, 12.5, 1.508379),
    (228.7925, 30.744914, None),
    (-122.41469, 15.783108, 1.508379),  # 35
    (0.0, 14.787634, None),
    (-242.5665, 18.003789, 1.508379),
    (-190.83752, 15.42511, None),
    (0.0, 17.692867, None),
    (-1515.56466, 29.747112, 1.508379),  # 40
    (-202.63904, 0.5, None),
    (0.0, 19.137374, 1.508379),
    (-548.37451, 0.5, None),
    (365.01801, 35.714381, 1.508379),
    (-522.01266, 11.33944, None),  # 45
    (-265.1318, 18.0, 1.508379),
    (-393.68064, 0.5, None),
    (285.54825, 36.047364, 1.508379),
    (-993.21023, 0.5, None),
    (149.49308, 29.91338, 1.508379),  # 50
    (287.03744, 0.563679, None),
    (129.5862, 42.64016, 1.508379),
    (307.42908, 6.661474, None),
    (658.06363, 28.496307, 1.508379),
    (62.8428, 25.034278, None),  # 55
    (60.40037, 19.49905, 1.508379),
    (128.40582, 1.659962, None),
    (171.80715, 18.547668, 1.508379),
    (942.00274, 16.680533, None),  # 59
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
