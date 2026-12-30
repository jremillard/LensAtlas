"""Camera lens, 4 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.14, -0.3205, 2.248, 26.6, 120.3, -1500.0, -2812.0, 48380.0, -100000.0),
    4: (3.831, 1.106, -19.41, 114.1, -106.8, -757.7, 259.4, 9856.0, -15020.0),
    5: (-5.349, 0.6387, -4.388, 4.554, 40.49, -172.2, -407.9, 2329.0, -2636.0),
    6: (-0.4655, -1.976, 3.103, 4.213, -16.17, -10.48, 79.66, 566.5, -818.8),
    7: (-4.98, -1.286, 5.246, -18.92, -14.98, 44.78, -45.9, -13.39, 249.1),
    8: (-3.156, -1.527, -1.031, 15.96, -39.99, -44.42, 99.26, 207.6, -314.2),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.409, 0.23958, 1.496999),  # 1
    (3.8957, 0.14642, None),
    (-0.425, 0.12883, 1.602929),
    (-0.9853, 0.01718, None),
    (0.6749, 0.18062, 1.508692),  # 5
    (0.668, 0.06954, None),
    (0.2611, 0.15696, 1.508692),
    (0.2666, 0.12024, None),
    (INF, 0.06871, 1.51633),
    (INF, 0.12299, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7345830B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
