"""Miniature camera lens, 5 elements, 3.63 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.08383528, -0.0189499, 0.2929541, -2.344762, 10.15402, -26.19725, 41.16742, -38.70242, 19.97579, -4.365525),
    3: (0.5159893, -0.3616493, -1.553735, 15.57759, -60.75976, 139.9965, -202.5015, 179.8641, -89.52364, 19.09439),
    4: (1.066306, -0.4480912, -1.458195, 16.80218, -65.41353, 148.2942, -210.0304, 182.1384, -88.00716, 18.04471),
    5: (-0.9814557, 0.01629409, -2.909055, 28.32357, -140.8133, 437.6881, -869.4893, 1071.27, -744.9257, 223.6398),
    6: (-1.0, -0.04668614, -1.922501, 13.18006, -55.77081, 149.2152, -253.8363, 266.2811, -157.6897, 40.83573),
    7: (-1.0, -0.1219317, -0.08431598, -0.3223502, 2.187057, -6.304358, 10.34338, -9.963075, 5.244292, -1.142116),
    8: (0.0, 0.07516854, -0.4593756, 1.082866, -2.183614, 3.037362, -2.777325, 1.576681, -0.4958395, 0.0658),
    9: (-2.30278, 0.07646362, -0.2902381, 0.4568366, -0.4828303, 0.3356138, -0.1188046, 0.007756817, 0.006155387, -0.001191835),
    10: (21.71846, -0.339241, 0.1974353, -0.02791666, -0.02545613, 0.0188136, -0.006299714, 0.001181492, -0.0001183193, 4.90714e-06),
    11: (-5.799983, -0.2115185, 0.1823209, -0.1195869, 0.05527455, -0.01747832, 0.003617663, -0.0004603568, 3.216932e-05, -9.261991e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.3576, None),  # 1
    (1.3712, 0.6187, 1.544),
    (3.2598, 0.0408, None),
    (3.0691, 0.205, 1.671),
    (2.5432, 0.3584, None),  # 5
    (INF, 0.3856, 1.535),
    (INF, 0.3673, None),
    (-4.4872, 0.5615, 1.544),
    (-1.1532, 0.203, None),
    (11.6591, 0.4437, 1.535),  # 10
    (1.0983, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.5145, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11947087B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
