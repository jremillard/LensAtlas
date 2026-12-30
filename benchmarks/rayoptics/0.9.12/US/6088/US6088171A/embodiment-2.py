"""Lithography lens for 193 nm, NA 0.6, 1/4, of quartz and fluorite, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 87.809583  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-362.32686, 73.0, 1.56019),  # 1
    (-309.5104, 0.5, None),
    (391.0032, 24.0, 1.56019),
    (-721.38993, 0.5, None),
    (227.13393, 25.5, 1.56019),  # 5
    (5705.55505, 0.5, None),
    (192.49202, 19.470434, 1.56019),
    (103.23979, 15.912587, None),
    (216.43156, 21.3, 1.56019),
    (-626.30729, 0.5, None),  # 10
    (700.0, 19.095104, 1.56019),
    (116.08921, 23.33846, None),
    (-253.52781, 15.382167, 1.56019),
    (238.54927, 21.216782, None),
    (-157.8249, 15.448042, 1.56019),  # 15
    (742.64342, 58.810956, None),
    (-3922.38675, 26.416153, 1.56019),
    (-188.0, 13.696393, None),
    (-131.3, 34.304033, 1.56019),
    (-234.31195, 0.5, None),  # 20
    (-3481.7668, 26.520978, 1.56019),
    (-324.3335, 0.5, None),
    (772.98524, 29.0, 1.56019),
    (-513.0, 0.5, None),
    (403.0, 28.0, 1.56019),  # 25
    (-2036.40977, 0.5, None),
    (220.05778, 42.6296, 1.56019),
    (-3600.0, 0.5, None),
    (-3785.46147, 31.537549, 1.56019),
    (150.37555, 11.66923, None),  # 30
    (246.26737, 16.443006, 1.56019),
    (156.76128, 40.146907, None),
    (-207.62202, 14.321328, 1.56019),
    (368.72637, 29.0, None),
    (0.0, 21.698779, None),  # 35
    (-148.87213, 14.010068, 1.56019),
    (9053.85035, 0.5, None),
    (4600.0, 32.0, 1.50138),
    (-178.53029, 0.5, None),
    (-1783.59259, 21.0, 1.56019),  # 40
    (-318.03867, 0.5, None),
    (412.1118, 38.720628, 1.50138),
    (-337.09142, 9.729076, None),
    (-231.04745, 21.0, 1.56019),
    (-1072.64383, 0.5, None),  # 45
    (620.0, 26.0, 1.56019),
    (-1083.02216, 0.5, None),
    (378.86703, 27.5, 1.56019),
    (-4093.90236, 0.5, None),
    (268.72335, 27.5, 1.56019),  # 50
    (1000.0, 0.5, None),
    (137.71322, 42.963984, 1.50138),
    (752.18201, 2.379423, None),
    (1127.95978, 22.281076, 1.56019),
    (103.84447, 6.365035, None),  # 55
    (121.81745, 39.251047, 1.56019),
    (-3500.0, 0.53042, None),
    (-3215.04047, 60.256455, 1.56019),
    (493.36069, 14.427099, None),  # 59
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
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
out["f"] = None  # this program cannot calculate it
print(json.dumps(out))
