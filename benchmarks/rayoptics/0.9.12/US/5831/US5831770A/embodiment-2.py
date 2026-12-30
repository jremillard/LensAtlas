"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 95.002  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (383.8269, 14.026, 1.50839),  # 1
    (266.325, 5.499, None),
    (382.6191, 19.919, 1.50839),
    (-448.3326, 0.999, None),
    (317.1354, 18.251, 1.50839),  # 5
    (-1063.684, 0.969, None),
    (219.6658, 19.484, 1.50839),
    (-3489.739, 0.979, None),
    (153.9521, 11.008, 1.50839),
    (93.7481, 13.309, None),  # 10
    (172.1542, 9.389, 1.50839),
    (103.2069, 18.389, None),
    (0.0, 13.231, 1.50839),
    (146.4322, 19.977, None),
    (-247.3179, 12.939, 1.50839),  # 15
    (264.888, 22.517, None),
    (-120.3809, 12.48, 1.50839),
    (-1183.926, 11.055, None),
    (-236.1758, 16.077, 1.50839),
    (-155.0974, 0.828, None),  # 20
    (606.228, 34.973, 1.50839),
    (-197.8414, 0.991, None),
    (1363.09, 22.522, 1.50839),
    (-385.0709, 0.999, None),
    (434.6219, 20.675, 1.50839),  # 25
    (-1613.166, 1.849, None),
    (162.2392, 28.431, 1.50839),
    (477.5166, 1.918, None),
    (158.6229, 18.386, 1.50839),
    (122.0405, 14.568, None),  # 30
    (192.4261, 18.943, 1.50839),
    (116.786, 30.097, None),
    (-180.8044, 11.565, 1.50839),
    (193.6045, 29.088, None),
    (-117.6017, 15.478, 1.50839),  # 35
    (0.0, 16.705, None),
    (-281.8313, 17.538, 1.50839),
    (-197.0364, 30.4, None),
    (-1287.112, 28.427, 1.50839),
    (-205.2784, 0.986, None),  # 40
    (1340.0, 19.372, 1.50839),
    (-734.1928, 0.976, None),
    (425.9667, 35.314, 1.50839),
    (-452.4529, 11.389, None),
    (-266.5251, 18.309, 1.50839),  # 45
    (-417.4679, 1.024, None),
    (281.1377, 37.708, 1.50839),
    (-873.6096, 0.983, None),
    (166.9185, 32.406, 1.50839),
    (344.9813, 1.302, None),  # 50
    (131.2756, 41.647, 1.50839),
    (358.3721, 9.572, None),
    (1330.69, 29.039, 1.50839),
    (63.7625, 24.329, None),
    (61.9425, 19.288, 1.50839),  # 55
    (161.9965, 5.136, None),
    (194.7332, 12.825, 1.50839),
    (1025.115, 18.512, None),  # 58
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
