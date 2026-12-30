"""Lithography lens for 248 nm, NA 0.55, 1/5, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 105.99385  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (723.32335, 28.0, 1.50839),  # 1
    (-571.27029, 2.0, None),
    (-8470.94995, 20.0, 1.50839),
    (324.13159, 7.92536, None),
    (360.4411, 28.0, 1.50839),  # 5
    (-432.97069, 1.0475, None),
    (397.04484, 27.0, 1.50839),
    (-825.96923, 0.97572, None),
    (214.74004, 31.0, 1.50839),
    (110.51892, 24.04713, None),  # 10
    (229.41181, 26.0, 1.50839),
    (-396.52854, 1.10686, None),
    (-1014.34, 17.0, 1.50839),
    (137.90605, 18.767, None),
    (-418.55207, 12.9, 1.50839),  # 15
    (138.89479, 26.88549, None),
    (-133.71351, 15.0, 1.50839),
    (561.35918, 52.53782, None),
    (1381.31, 35.0, 1.50839),
    (-188.69074, 14.91509, None),  # 20
    (-134.03345, 22.8, 1.50839),
    (-198.6918, 2.79782, None),
    (-3029.37, 27.0, 1.50839),
    (-333.96362, 2.87255, None),
    (905.53484, 28.0, 1.50839),  # 25
    (-611.80005, 2.4978, None),
    (254.70879, 30.0, 1.50839),
    (3936.53, 1.64701, None),
    (239.51669, 31.0, 1.50839),
    (-1238.94, 5.60527, None),  # 30
    (-2379.42001, 21.0, 1.50839),
    (150.43068, 9.7689, None),
    (209.21387, 17.0, 1.50839),
    (149.67785, 31.54706, None),
    (-199.55198, 15.9, 1.50839),  # 35
    (341.763, 41.13, None),
    (0.0, 16.5788, None),
    (-170.753, 18.0, 1.50839),
    (-3700.60999, 6.28784, None),
    (-1025.75, 23.0, 1.50839),  # 40
    (-212.37919, 1.14438, None),
    (-3009.97, 23.0, 1.50839),
    (-312.33647, 2.92283, None),
    (401.05778, 37.0, 1.50839),
    (-361.42967, 12.43498, None),  # 45
    (-231.63315, 27.0, 1.50839),
    (-319.48896, 1.10071, None),
    (355.64919, 25.0, 1.50839),
    (3678.53, 4.83032, None),
    (177.43364, 32.0, 1.50839),  # 50
    (553.83964, 3.29194, None),
    (137.68248, 39.9, 1.50839),
    (330.86342, 9.82671, None),
    (587.42747, 23.0, 1.50839),
    (81.23164, 7.04896, None),  # 55
    (93.74477, 71.0, 1.50839),
    (1555.42999, 28.96856, None),  # 57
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
