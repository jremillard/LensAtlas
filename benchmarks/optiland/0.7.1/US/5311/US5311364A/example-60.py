"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.055108, -3.86205e-06, -1.64787e-08, 1.32954e-10, -2.29872e-12),
    7: (-0.012391, 5.70612e-06, -4.10811e-08, 9.18516e-10, -4.99304e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.403, 6.3, 1.816),  # 1
    (138.21, 1.728, 1.77622),
    (40.787, 0.1, None),
    (17.105, 3.184, 1.847),
    (11.224, 10.084, None),  # 5
    (-10.624, 2.411, 1.847),
    (-14.625, 0.1, None),
    (-91.884, 1.034, 1.79461),
    (82.505, 4.936, 1.835),
    (-20.791, 28.871, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.092539, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-60")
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
