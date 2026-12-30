"""Infrared lens for driver monitoring with a glass front lens and two plastic lenses, 3 elements, 3.6 mm, f/1.99. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-7.705, -0.139, -0.096, 0.093, 0.043, -0.031),
    5: (-4.581, -0.257, 0.245, -0.206, 0.107, -0.018),
    6: (-1.164, -0.184, 0.104, -0.03, 0.0038, -0.000133),
    7: (-6.765, -0.096, 0.039, -0.00972, 0.0011, -5.51e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.16, None),  # 1
    (2.131, 0.93, 1.7151),
    (5.982, 0.95, None),
    (-1.907, 0.91, 1.6131),
    (-0.969, 0.07, None),  # 5
    (3.596, 0.5, 1.6131),
    (1.073, 0.3, None),
    (INF, 0.3, 1.508),
    (INF, 0.48, None),
    (INF, 0.4, 1.508),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11579409B2/embodiment-1")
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
