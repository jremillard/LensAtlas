"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.8164, -0.20149, 0.16121, -0.70842, 0.47295),
    3: (-3.2085, -0.19378, -0.012206, 0.081481, -0.10139),
    4: (0.0, 0.053097, 0.029052, -0.018627, 0.0017525),
    5: (-5.2416, 0.039126, 0.032573, 0.0029813, -0.007929),
    6: (0.0, -0.084473, 0.032379, -0.010481, 0.00029594),
    7: (0.0, 0.013909, -0.0096102, 0.0018961, -0.0009808),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-3.5483, 0.9441, 1.52542),
    (-0.7869, 0.1, None),
    (5.1411, 0.6, 1.58423),
    (0.8668, 0.5579, None),  # 5
    (2.7069, 0.731, 1.52542),
    (40.9062, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.5575, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-5")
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
