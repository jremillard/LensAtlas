"""Lithography lens for 365 nm, NA 0.6, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 38  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 87.583  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (610.0931, 13.457, 1.61298),  # 1
    (276.5205, 16.093, None),
    (1636.474, 26.146, 1.61536),
    (-268.0358, 0.902, None),
    (147.5787, 27.136, 1.61536),  # 5
    (-2953.579, 0.903, None),
    (172.782, 21.104, 1.61536),
    (0.0, 2.942, None),
    (-1305.519, 8.523, 1.61298),
    (83.4389, 15.896, None),  # 10
    (275.7692, 19.035, 1.48734),
    (-219.544, 0.896, None),
    (3000.03, 16.702, 1.61536),
    (96.8293, 24.649, None),
    (-118.7918, 13.921, 1.61536),  # 15
    (387.2409, 23.633, None),
    (-86.3493, 15.076, 1.61536),
    (1473.318, 0.902, None),
    (1294.431, 31.438, 1.48734),
    (-131.0925, 0.454, None),  # 20
    (-287.8875, 20.745, 1.61536),
    (-165.2247, 0.448, None),
    (-1789.386, 26.477, 1.61536),
    (-284.3292, 0.611, None),
    (409.7504, 28.843, 1.61536),  # 25
    (-643.5773, 0.637, None),
    (180.97, 34.003, 1.61536),
    (1795.217, 0.626, None),
    (206.8631, 21.168, 1.61536),
    (123.5155, 0.629, None),  # 30
    (121.0004, 19.23, 1.61298),
    (104.26, 34.38, None),
    (-268.7068, 14.098, 1.61298),
    (196.7689, 26.161, None),
    (-114.8807, 10.696, 1.61298),  # 35
    (797.4471, 0.896, None),
    (575.0873, 17.111, 1.48734),
    (-474.8231, 19.815, None),
    (-400.0702, 23.997, 1.48734),
    (-154.7778, 0.648, None),  # 40
    (491.6362, 35.816, 1.48734),
    (-280.5568, 0.447, None),
    (631.9865, 28.693, 1.61536),
    (-880.8443, 25.761, None),
    (-182.5599, 23.39, 1.61298),  # 45
    (-302.7538, 0.444, None),
    (619.3759, 27.786, 1.61536),
    (-529.1065, 0.446, None),
    (155.8115, 37.377, 1.48734),
    (980.3591, 0.437, None),  # 50
    (113.0551, 37.595, 1.48734),
    (503.2195, 4.279, None),
    (1232.229, 16.729, 1.61298),
    (76.466, 4.767, None),
    (87.1127, 32.907, 1.48734),  # 55
    (-1066.042, 0.879, None),
    (520.6122, 14.917, 1.61298),
    (84.7557, 0.885, None),
    (62.7355, 23.713, 1.48734),
    (269.7017, 14.121, None),  # 60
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
