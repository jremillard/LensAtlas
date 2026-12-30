"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, fifth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object
OBJECT_INDEX = 1.00030168

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    21: (-0.459313, 0.0, 1.02e-14, -5.02e-19, 7.89e-23, -5.82e-27, 2.63e-31, -6.44e-36, 6.64e-41),
    22: (-0.341948, 0.0, -4.95e-15, 2.15e-19, -9.13e-23, 1.06e-26, -7.2e-31, 2.52e-35, -3.58e-40),
    26: (0.0, -8.7e-08, -1.61e-12, 1.9e-16, -5.76e-20, 1.91e-23, -5.62e-27, 7.41e-31, -4.73e-35),
    30: (0.0, 1.71e-07, 6.01e-12, 5.8e-17, -5.21e-20, -8.66e-24, -1.36e-27, 6.08e-31, -5.19e-35),
    31: (0.0, -5.72e-08, -2.3e-13, 1.96e-16, -1.01e-20, -1.44e-23, 2.35e-27, -1.26e-31, -3.01e-36),
    37: (0.0, -5.65e-08, 8.17e-14, 8.43e-17, -7.58e-22, -6.19e-26, -8.89e-31, 1e-34, -1.44e-39),
    41: (0.0, -2.58e-08, 3.95e-12, -2.5e-16, 2.34e-20, -2.23e-24, 1.68e-28, -7.72e-33, 1.6e-37),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (287.201368, 23.165416, 1.5607857),  # 1
    (9548.563984, 5.351787, 1.00029966),
    (237.938727, 27.034898, 1.5607857),
    (9748.474128, 5.009226, 1.00029966),
    (162.029839, 30.440188, 1.5607857),  # 5
    (97.700439, 24.108143, 1.00029966),
    (285.67649, 59.994975, 1.5607857),
    (-212.500863, 1.413267, 1.00029966),
    (231.286954, 59.984338, 1.5607857),
    (-272.808567, 19.053716, 1.00029966),  # 10
    (470.335844, 27.320605, 1.5607857),
    (-139.04097, 1.780746, 1.00029966),
    (-127.442683, 14.466354, 1.5607857),
    (-301.722518, 29.641205, 1.00029966),
    (-87.764582, 15.000004, 1.5607857),  # 15
    (-141.229355, 34.507463, 1.00029966),
    (-259.685309, 20.689312, 1.5607857),
    (-163.685953, 1.001108, 1.00029966),
    (-425.644839, 25.473178, 1.5607857),
    (-177.604049, 271.436522, 1.00029966),  # 20
    (-192.411117, -231.436522, "mirror"),
    (181.316474, 275.635733, "mirror"),
    (160.280773, 39.766183, 1.5607857),
    (433.630809, 1.168124, 1.00029966),
    (172.894805, 12.000005, 1.5607857),  # 25
    (142.708343, 25.834202, 1.00029966),
    (-522.138568, 12.0, 1.5607857),
    (98.617841, 39.707255, 1.00029966),
    (-242.043593, 13.973969, 1.5607857),
    (-428.430378, 1.113943, 1.00029966),  # 30
    (1395.872365, 59.770439, 1.5607857),
    (-200.881136, 0.999953, 1.00029966),
    (-796.373326, 36.651147, 1.5607857),
    (-231.145256, 0.999958, 1.00029966),
    (1394.739591, 34.401193, 1.5607857),  # 35
    (-367.962973, 0.999965, 1.00029966),
    (501.517244, 61.420268, 1.5607857),
    (-252.939454, -26.770128, 1.00029966),
    (0.0, 27.770123, 1.00029966),
    (219.357199, 45.58316, 1.5607857),  # 40
    (-692.879408, 0.999976, 1.00029966),
    (89.810973, 40.252244, 1.5607857),
    (252.083859, 1.000011, 1.00029966),
    (72.146642, 41.286323, 1.5607857),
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
