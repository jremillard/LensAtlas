"""Lithography lens for the i line (365 nm), NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.01  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 84.123872  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-951.33153, 20.0, 1.612625),  # 1
    (328.4027, 11.615595, None),
    (1109.71657, 35.693397, 1.666368),
    (-327.15949, 0.5, None),
    (261.16408, 39.751581, 1.612625),  # 5
    (-1235.04082, 0.5, None),
    (334.00762, 20.0, 1.612625),
    (187.75513, 34.269996, None),
    (-390.03162, 20.644257, 1.612625),
    (-264.25127, 0.5, None),  # 10
    (210.27926, 38.383905, 1.511828),
    (-752.13337, 2.841432, None),
    (-1007.92672, 22.203955, 1.580136),
    (-409.2138, 0.5, None),
    (-1001.40074, 20.0, 1.627413),  # 15
    (128.67693, 27.504246, None),
    (-270.43314, 20.09, 1.666368),
    (187.54226, 27.126791, None),
    (-143.68015, 21.210283, 1.579186),
    (-5826.4208, 13.327757, None),  # 20
    (-258.21162, 24.843655, 1.635999),
    (-192.18597, 0.546332, None),
    (-1125.70869, 29.743117, 1.627413),
    (-288.21658, 0.511031, None),
    (689.64259, 50.0, 1.627413),  # 25
    (-270.15814, 1.158059, None),
    (244.33671, 36.628192, 1.627413),
    (948.32376, 3.41517, None),
    (166.62922, 31.199204, 1.579186),
    (149.26899, 20.786147, None),  # 30
    (211.74293, 21.049728, 1.666368),
    (128.22121, 35.799281, None),
    (-212.84984, 20.0, 1.535755),
    (338.5165, 41.615473, None),
    (-116.03345, 20.0, 1.635999),  # 35
    (-3592.83679, 1.426549, None),
    (-1903.69418, 44.088236, 1.511828),
    (-156.59803, 25.024504, None),
    (0.0, 24.286788, None),
    (-1468.00713, 30.701222, 1.612625),  # 40
    (-362.7697, 1.155016, None),
    (736.24134, 37.414984, 1.612625),
    (-725.19343, 0.931636, None),
    (395.47939, 46.864994, 1.612625),
    (-628.17366, 6.084888, None),  # 45
    (-432.40464, 20.0, 1.619289),
    (797.91775, 0.5, None),
    (518.70713, 32.680034, 1.627413),
    (-3569.9647, 0.5, None),
    (200.43793, 46.06246, 1.511828),  # 50
    (2012.07031, 0.5, None),
    (128.67901, 42.868, 1.511828),
    (379.05221, 4.39513, None),
    (680.66322, 20.0, 1.635999),
    (83.53749, 9.16857, None),  # 55
    (113.32161, 28.840732, 1.511828),
    (520.44519, 3.350661, None),
    (381.0535, 26.818229, 1.635999),
    (77.51079, 0.5, None),
    (65.17198, 26.965076, 1.635999),  # 60
    (4028.68144, 15.603331, None),  # 61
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
