"""Lithography lens for 193 nm, NA 0.8, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 36
EPD = 1.0  # no value depends on it
DISTANCE = 32.75  # of the object
OBJECT_INDEX = 0.999982

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.8184588e-08, -3.4154428e-12, 1.5764865e-16, 2.223252e-20, -7.9813714e-24, 7.1685766e-28),
    5: (0.0, 2.6561042e-08, 7.8262804e-13, -2.4383904e-16, -2.4860738e-20, 8.20928858e-24, -8.5904366e-28),
    20: (0.0, 2.0181058e-08, -7.3832637e-13, 3.2441071e-18, -1.0806428e-22, -4.8624119e-26, 1.071849e-30),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (469.70813, 14.548, 1.560289),  # 1
    (-20081.10295, 5.1612, 0.999712),
    (354.86345, 18.8041, 1.560289),
    (-334.1575, 9.4004, 0.999712),
    (381.44025, 28.0599, 1.560289),  # 5
    (140.16853, 27.1615, 0.999712),
    (-149.8959, 23.2652, 1.560289),
    (229.41466, 33.1065, 0.999712),
    (-105.40274, 7.0, 1.560289),
    (-336.5562, 16.9549, 0.999712),  # 10
    (-165.03805, 10.7419, 1.560289),
    (-147.21753, 0.7575, 0.999712),
    (-314.39712, 27.771, 1.560289),
    (-145.41305, 0.75, 0.999712),
    (-50326.68803, 38.7705, 1.560289),  # 15
    (-211.33124, 0.75, 0.999712),
    (184.32395, 41.8364, 1.560289),
    (1282.45923, 0.75, 0.999712),
    (153.97703, 35.815, 1.560289),
    (538.04124, 8.4636, 0.999712),  # 20
    (180.72102, 7.8641, 1.560289),
    (116.9483, 38.5761, 0.999712),
    (-292.06054, 7.0, 1.560289),
    (121.89815, 26.8278, 0.999712),
    (-416.86096, 7.0, 1.560289),  # 25
    (320.06306, 34.0097, 0.999712),
    (-106.74033, 7.1599, 1.560289),
    (842.66128, 12.413, 0.999712),
    (-531.44217, 35.227, 1.560289),
    (-173.85357, 0.75, 0.999712),  # 30
    (5293.05144, 34.6817, 1.560289),
    (-359.30358, 5.8421, 0.999712),
    (1423.10335, 73.8658, 1.560289),
    (-302.64507, 11.7059, 0.999712),
    (INF, -4.1059, 0.999712),  # 35
    (644.68375, 29.3314, 1.560289),
    (-1224.04524, 0.75, 0.999712),
    (324.02485, 28.795, 1.560289),
    (1275.35626, 44.6599, 0.999712),
    (-246.29714, 25.7695, 1.560289),  # 40
    (-260.21284, 0.75, 0.999712),
    (265.62632, 25.9894, 1.560289),
    (689.74229, 1.8638, 0.999712),
    (148.08236, 25.7315, 1.560289),
    (256.3265, 14.8743, 0.999712),  # 45
    (130.15491, 28.8792, 1.560289),
    (554.81058, 6.6463, 0.999712),
    (INF, 67.6214, 1.501436),
    (INF, 0.9, 0.999712),
    (INF, 4.0, 1.560289),  # 50
    (INF, 12.0035, 0.999982),  # 51
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US6788387B2/table-2")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE, front=OBJECT_INDEX)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
