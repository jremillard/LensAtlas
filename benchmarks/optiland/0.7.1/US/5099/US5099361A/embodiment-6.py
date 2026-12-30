"""Projection lens, 12 elements, 50.15 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.8676696, 4.922937e-08, -2.681624e-11, 4.039305e-15, -6.315714e-19),
    17: (12.04351, 8.134826e-08, 3.285905e-12, -3.382158e-14, 1.685514e-17),
    20: (-17.60054, -2.229407e-07, 8.47412e-11, 3.501296e-14, -6.16202e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (138.102, 8.4, 1.51825),  # 1
    (3278.162, 5.18, None),
    (48.685, 6.0, 1.51825),
    (29.654, 11.06, None),
    (1869.065, 2.21, 1.52555),  # 5
    (27.929, 18.76, None),
    (74.902, 17.33, 1.85503),
    (-372.104, 6.68, None),
    (271.686, 17.77, 1.79013),
    (-25.786, 2.0, 1.76169),  # 10
    (74.081, 4.62, None),
    (-81.511, 4.5, 1.77622),
    (-43.199, 1.49, None),
    (204.097, 4.11, 1.79196),
    (-122.218, 33.6, None),  # 15
    (-45.791, 2.66, 1.62059),
    (288.771, 6.11, None),
    (-339.448, 11.2, 1.68083),
    (-52.879, 0.25, None),
    (237.092, 11.05, 1.77622),  # 20
    (-107.581, 6.7, None),
    (INF, 43.3, 1.51825),
    (INF, 0.09810072, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5099361A/embodiment-6")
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
