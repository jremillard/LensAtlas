"""Projection lens for a television tube, 84.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.14278, -1.2928e-07, -4.2533e-10, 1.5913e-14, 2.2409e-17),
    2: (3.03468, -2.2978e-07, -5.2783e-10, 1.2357e-13, -2.1059e-17),
    7: (0.0, 3.2759e-07, 4.3299e-10, 4.9903e-13, -3.318e-16),
    8: (12.78419, 1.8182e-06, 2.1562e-10, 1.1299e-12, -4.4354e-16),
    9: (0.3167, -1.7305e-06, 2.516e-09, -1.6231e-12, 5.4321e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (79.70009, 6.0, 1.4915),  # 1
    (100.57599, 18.79, None),
    (INF, 17.0, None),
    (71.17807, 23.029, 1.6031),
    (-90.82699, 4.0, 1.7552),  # 5
    (-161.4041, 14.365, None),
    (-960.38209, 7.059, 1.4915),
    (-155.87479, 34.0, None),
    (-46.18203, 3.3, 1.5),
    (-49.0167, 8.0, 1.435),  # 10
    (INF, 13.0, 1.563),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5633757A/table-1")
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
