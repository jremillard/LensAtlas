"""Lithography lens for 365 nm, NA 0.3, 1/2.5, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.365  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 66.958  # of the object

ROWS = [  # radius, thickness, index
    (-590.3602, 17.187, 1.61536),  # 1
    (-247.2986, 11.149, None),
    (-141.4186, 12.5, 1.61298),
    (592.7528, 8.779, None),
    (1693.5, 35.323, 1.61536),  # 5
    (-181.2212, 1.297, None),
    (359.69, 31.975, 1.61536),
    (-436.8156, 0.417, None),
    (272.679, 16.667, 1.61536),
    (203.2115, 5.189, None),  # 10
    (249.706, 27.859, 1.48734),
    (-833.3333, 0.417, None),
    (150.8961, 26.445, 1.61536),
    (92.976, 25.814, None),
    (-494.8144, 12.5, 1.61536),  # 15
    (154.4961, 52.083, None),
    (-109.5902, 18.03, 1.61298),
    (-4166.67, 18.75, None),
    (-558.4031, 33.333, 1.48734),
    (-153.2906, 16.83, None),  # 20
    (-510.6857, 19.362, 1.61536),
    (-249.6976, 0.417, None),
    (2759.07, 33.333, 1.48734),
    (-204.7557, 0.417, None),
    (198.3871, 25.098, 1.61536),  # 25
    (765.2665, 0.417, None),
    (186.3753, 19.881, 1.61536),
    (369.6797, 1.171, None),
    (172.2863, 20.796, 1.61536),
    (239.5223, 12.69, None),  # 30
    (470.2886, 23.902, 1.61536),
    (82.5312, 16.699, None),
    (-210.5282, 29.277, 1.61298),
    (173.4522, 19.71, None),
    (INF, 5.844, None),  # 35
    (-161.8557, 12.5, 1.61298),
    (-966.7899, 27.185, None),
    (-564.2941, 16.575, 1.61536),
    (-188.0721, 0.417, None),
    (542.4653, 13.931, 1.61536),  # 40
    (-18771.98, 0.417, None),
    (227.1766, 29.254, 1.48734),
    (-237.4964, 0.417, None),
    (217.3657, 22.437, 1.61536),
    (-992.8784, 7.486, None),  # 45
    (-257.7989, 12.5, 1.61298),
    (117.9183, 1.851, None),
    (120.6975, 25.724, 1.61535),
    (1294.79, 0.417, None),
    (193.0318, 32.321, 1.48734),  # 50
    (-587.1447, 28.79, None),
    (-811.6837, 20.343, 1.61536),
    (-240.9737, 22.422, None),
    (-125.4616, 12.5, 1.61536),
    (152.5752, 0.417, None),  # 55
    (76.9324, 18.904, 1.61536),
    (2095.86, 24.679, None),  # 57
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084723A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
