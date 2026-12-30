"""Lithography lens for 248 nm, NA 0.8, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.3  # nm
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 52.9706  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, -1.0457918e-07, 3.7706931e-12, 6.1848526e-17, -1.3820933e-20, 3.6532387e-25, -1.1262277e-29),
    14: (-45.32178, 1.938678e-08, -2.2407622e-12, -4.2016344e-16, 4.5154959e-20, -1.9814724e-24, -4.3279363e-29),
    22: (0.0, 5.7428624e-09, 2.2697489e-13, -7.1160755e-19, -7.2410634e-22, 3.2264998e-26, -5.5715555e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1160.20105, 13.5756, 1.508373),  # 1
    (-363.46168, 0.75, 0.999982),
    (256.92295, 20.1184, 1.508373),
    (-429.93637, 0.75, 0.999982),
    (353.94471, 15.3795, 1.508373),  # 5
    (-1064.3463, 0.75, 0.999982),
    (365.62225, 10.0788, 1.508373),
    (150.28204, 24.6344, 0.999982),
    (-160.21163, 7.0, 1.508373),
    (138.6901, 21.4314, 0.999982),  # 10
    (-257.682, 7.0, 1.508373),
    (280.52202, 27.7747, 0.999982),
    (-122.86419, 7.0, 1.508373),
    (-524.02005, 21.227, 0.999982),
    (-334.9936, 27.7619, 1.508373),  # 15
    (-142.00372, 0.75, 0.999982),
    (-1079.51219, 40.8554, 1.508373),
    (-172.00795, 0.75, 0.999982),
    (438.67858, 43.4, 1.508373),
    (-378.94602, 0.75, 0.999982),  # 20
    (162.42382, 51.1885, 1.508373),
    (-5736.26278, 0.75, 0.999982),
    (165.15494, 14.753, 1.508373),
    (110.95539, 37.6018, 0.999982),
    (-2352.60464, 7.0, 1.508373),  # 25
    (158.84317, 34.9167, 0.999982),
    (-168.34448, 7.0, 1.508373),
    (245.44885, 39.3735, 0.999982),
    (-113.75821, 7.0, 1.508373),
    (666.8588, 23.5469, 0.999982),  # 30
    (-278.47485, 16.7462, 1.508373),
    (-195.62311, 0.75, 0.999982),
    (1596621.3049, 37.6629, 1.508373),
    (-223.02293, 0.75, 0.999982),
    (2651.21287, 31.3744, 1.508373),  # 35
    (-371.06734, 0.75, 0.999982),
    (1313.12466, 25.1961, 1.508373),
    (-666.161, 0.0, 0.999982),
    (0.0, 9.5632, 0.999982),
    (812.62806, 22.4028, 1.508373),  # 40
    (-1458.91764, 10.9629, 0.999982),
    (344.45037, 42.1137, 1.508373),
    (-765.47811, 29.1268, 0.999982),
    (-250.24553, 7.0, 1.508373),
    (-632.30447, 15.5964, 0.999982),  # 45
    (-398.61314, 20.584, 1.508373),
    (-242.623, 1.201, 0.999982),
    (143.95358, 37.105, 1.508373),
    (419.96225, 0.8946, 0.999982),
    (120.37736, 30.9217, 1.508373),  # 50
    (263.87928, 14.8885, 0.999982),
    (1886.79345, 7.6305, 1.508373),
    (277.58693, 3.7474, 0.999982),
    (144.27214, 50.1938, 1.508373),
    (423.41846, 15.0, 0.999982),  # 55
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
