"""Camera lens, 6 elements, 6.2 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    2: (0.0, 0.15479, 0.0025578, 6.5957e-05, 3.0586e-06, 1.5978e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.168, 0.434, 1.58313),  # 1
    (221.093, 4.156, None),
    (6.633, 1.427, 1.7859),
    (-28.421, 1.613, None),
    (INF, 1.117, None),  # 5
    (-4.272, 0.434, 1.84666),
    (12.396, 0.124, None),
    (-81.56, 1.0, 1.79952),
    (-4.425, 0.0, None),
    (121.374, 1.0, 1.7859),  # 10
    (-8.077, 2.0, None),
    (INF, 4.3, 1.5168),
    (INF, 2.0, None),
    (INF, 1.1, 1.5168),
    (-10.767, 0.99316, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999324A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
