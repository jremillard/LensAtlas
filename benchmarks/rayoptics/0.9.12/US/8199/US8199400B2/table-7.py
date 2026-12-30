"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, third example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 35.099987  # of the object
OBJECT_INDEX = 1.00030168

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, 6.03e-08, 7.6e-12, -2.87e-17, -1.68e-21, 1.4e-24, 2.15e-30, -1.03e-32, 1.22e-36),
    10: (0.0, 4.24e-07, -3.19e-11, 1.88e-14, -2.25e-18, 1.47e-21, 4.27e-25, -5.55e-28, 1.42e-31),
    17: (-0.746204, 0.0, 3.46e-14, -2.87e-19, 1.04e-22, -7.95e-27, 3.94e-31, -1.07e-35, 1.22e-40),
    18: (-0.286924, 0.0, 6.73e-15, -1.19e-18, 2.14e-22, -2.28e-26, 1.46e-30, -5.11e-35, 7.66e-40),
    22: (0.0, -1.62e-07, 5.78e-12, 2.8e-16, 2.7e-22, -1.87e-24, 1.45e-28, -5.39e-33, 1.42e-36),
    30: (0.0, 5.31e-08, 1.81e-12, 1.2e-16, -4.21e-21, -3.09e-25, -6.36e-31, -1.97e-33, -7.59e-38),
    31: (0.0, -5.32e-08, -1.14e-13, 8.83e-17, -8.32e-21, 3.44e-25, -3.35e-29, 1.94e-33, -2.07e-37),
    38: (0.0, -3.9e-08, 4.45e-15, 4.67e-17, -1.21e-21, 3.05e-27, 9.87e-32, 3.24e-38, 7.29e-42),
    41: (0.0, -2.16e-08, 2.47e-12, -8.51e-17, 3.85e-21, -1.62e-25, 5.85e-30, -6.78e-35, -7.43e-40),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (127.537708, 53.812686, 1.5607857),  # 1
    (-1424.403792, 3.183483, None),
    (-759.069196, 12.0, 1.5607857),
    (433.221851, 0.999992, 1.00029966),
    (138.239142, 29.708609, 1.5607857),  # 5
    (417.683183, 28.068546, 1.00029966),
    (178.55362, 36.417688, 1.5607857),
    (-494.07005, 2.060781, 1.00029966),
    (155.188372, 24.032084, 1.5607857),
    (599.310224, 35.766015, 1.00029966),  # 10
    (-222.232519, 15.518078, 1.5607857),
    (-158.540648, 83.688942, 1.00029966),
    (-340.58772, 31.059836, 1.5607857),
    (-151.34275, 0.999997, 1.00029966),
    (-3390.668582, 33.959537, 1.5607857),  # 15
    (-231.522766, 249.6227, 1.00029966),
    (-184.547095, -209.6227, "mirror"),
    (167.029818, 249.92793, "mirror"),
    (621.261771, 25.224239, 1.5607857),
    (-556.892379, 11.423072, 1.00029966),  # 20
    (928.352541, 31.861443, 1.5607857),
    (-3894.042096, 4.258076, 1.00029966),
    (-515.240387, 10.001518, 1.5607857),
    (128.35306, 19.188164, 1.00029966),
    (308.870114, 10.000043, 1.5607857),  # 25
    (137.165863, 21.160324, 1.00029966),
    (535.690303, 10.000083, 1.5607857),
    (270.832047, 16.021774, 1.00029966),
    (6886.310806, 36.167214, 1.5607857),
    (-205.759199, 3.943304, 1.00029966),  # 30
    (-673.879021, 20.931667, 1.5607857),
    (-289.392079, 17.53001, 1.00029966),
    (-578.552137, 45.351534, 1.5607857),
    (-180.862466, 0.999999, 1.00029966),
    (486.683329, 67.153511, 1.5607857),  # 35
    (-560.582675, -0.510173, 1.00029966),
    (0.0, 8.553303, 1.00029966),
    (804.757635, 41.461871, 1.5607857),
    (-290.647705, 1.000095, 1.00029966),
    (251.571322, 46.634322, 1.5607857),  # 40
    (-989.86448, 1.000042, 1.00029966),
    (86.546078, 40.283002, 1.5607857),
    (219.985874, 0.999974, 1.00029966),
    (87.427095, 40.057397, 1.5607857),
    (0.0, 3.0, 1.43667693),  # 45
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
