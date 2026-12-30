"""Lithography lens for 157 nm, NA 0.75, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1576  # um
STOP = 41
EPD = 1.0  # no value depends on it
DISTANCE = 28.4713  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.16728e-07, -4.98736e-12, 1.05871e-15, -1.10882e-19),
    18: (4.40349, -1.93335e-08, -5.16149e-12, 1.76471e-17, -8.44115e-20),
    54: (0.0, -6.86103e-09, -3.01927e-12, 4.16805e-16, -2.2017e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-115.7621, 4.641, 1.5584),  # 1
    (213.181, 4.2404, None),
    (792.2783, 12.3286, 1.5584),
    (-136.4601, 0.3315, None),
    (1067.0745, 11.0939, 1.5584),  # 5
    (-181.7748, 0.3315, None),
    (378.1984, 11.4883, 1.5584),
    (-265.5741, 0.3315, None),
    (224.651, 12.9746, 1.5584),
    (-375.3866482477, 0.3315, None),  # 10
    (133.5672, 13.6914, 1.5584),
    (71.0135, 15.6747, None),
    (-337.663, 4.641, 1.5584),
    (109.9077, 14.0503, None),
    (-131.6748, 4.641, 1.5584),  # 15
    (150.8187, 20.8572, None),
    (-104.0376, 4.641, 1.5584),
    (-331.0819758972, 6.1949, None),
    (-143.8077, 10.1477, 1.5584),
    (-93.3047, 0.6281, None),  # 20
    (5969.0673, 19.7977, 1.5584),
    (-134.8494, 0.3315, None),
    (263.7742, 24.3807, 1.5584),
    (-215.7957, 48.1858, None),
    (113.7579, 20.6518, 1.5584),  # 25
    (-2952.207, 1.8185, None),
    (122.746, 14.5159, 1.5584),
    (75.1878, 19.3036, None),
    (-201.8765, 4.641, 1.5584),
    (212.72, 12.0563, None),  # 30
    (-119.9368, 4.641, 1.5584),
    (140.1595, 26.4165, None),
    (-75.197, 4.6924, 1.5584),
    (2139.9405, 8.165, None),
    (-272.6518, 12.5284, 1.5584),  # 35
    (-115.0768, 0.4687, None),
    (-5512.2722, 23.6457, 1.5584),
    (-144.7103, 0.4584, None),
    (970.7047, 14.9265, 1.5584),
    (-274.144, -16.575, None),  # 40
    (INF, 23.763, None),
    (571.8065, 11.7771, 1.5584),
    (-697.0709, 0.3315, None),
    (301.5827, 22.9521, 1.5584),
    (-274.0065, 10.8509, None),  # 45
    (-146.5289, 20.8507, 1.5584),
    (-353.9458, 12.8151, None),
    (-213.2199, 11.9362, 1.5584),
    (-145.9024, 0.3321, None),
    (112.5118, 19.4075, 1.5584),  # 50
    (289.2105, 0.5204, None),
    (88.5495, 18.2007, 1.5584),
    (163.9744, 9.573, None),
    (636.1889735727, 8.0308, 1.5584),
    (275.3482, 0.6374, None),  # 55
    (90.0474, 50.2333, 1.5584),
    (198.6691, 4.0611, None),
    (INF, 1.989, 1.5584),
    (INF, 7.956, None),  # 59
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6788471B2/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
