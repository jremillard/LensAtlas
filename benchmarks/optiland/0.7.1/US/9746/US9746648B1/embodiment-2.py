"""Infrared lens, 4 elements, 1.24 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-19.344, 0.63906, -0.64418, -0.33596, 1.0656, -1.0869, -1.3562),
    3: (-41.274, 1.7297, -4.1896, 18.91, -68.506, 97.292, -55.061),
    5: (19.796, 1.0624, -6.3821, 19.827, -105.23, 466.18, -1111.6),
    6: (-1.3866, 0.10126, -2.5618, 9.5996, -1.261, -93.848, 144.8),
    7: (-0.53218, 1.9722, -1.2814, -24.069, 236.99, -705.42, 794.89),
    8: (-1.9814, -1.2325, 9.2894, -48.854, 144.4, -214.89, 133.8),
    9: (-7.4578, -0.48679, 6.89, -39.822, 112.64, -164.79, 96.151),
    10: (-5.562, -1.3429, 9.4017, -38.079, 86.181, -105.39, 53.559),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.4, None),  # 1
    (-2.076, 0.27, 1.5264),
    (-2.155, 0.164, None),
    (INF, -0.043, None),
    (2.343, 0.525, 1.5264),  # 5
    (-1.187, 0.278, None),
    (-0.438, 0.339, 1.6149),
    (-0.509, 0.032, None),
    (0.765, 0.279, 1.6149),
    (0.77, 0.54, None),  # 10
    (INF, 0.3, 1.51),
    (INF, 0.045, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9746648B1/embodiment-2")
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
