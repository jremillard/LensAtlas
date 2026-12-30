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
    3: (0.760176, 2.28114e-06, -1.11753e-08, -3.876e-11, 7.21837e-13),
    10: (-0.050494, 2.15463e-06, -6.94992e-09, 4.70402e-11, -7.40005e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.62, 7.059, 1.816),  # 1
    (108.907, 2.632, 1.84666),
    (40.802, 0.1, None),
    (16.176, 2.899, 1.84666),
    (10.994, 10.402, None),  # 5
    (-9.265, 2.36, 1.84666),
    (-12.442, 0.1, None),
    (-141.098, 2.41, 1.84666),
    (108.753, 5.388, 1.816),
    (-21.031, 27.023, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.120181, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-52")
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
