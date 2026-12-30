"""Camera lens, 4 elements, 6.26 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-24.8751, 0.00888268, -0.000874691, 2.32983e-05, 1.28404e-07),
    2: (1.86308, 0.00844777, 0.000301853, -2.29202e-07, 1.29847e-08),
    9: (-0.979981, -0.00194599, -0.000144249, 1.55436e-05, -1.91172e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.787, 0.6, 1.56865),  # 1
    (3.4, 0.45, None),
    (INF, 0.9, None),
    (4.675, 1.95, 1.834),
    (-4.675, 0.576, None),  # 5
    (-3.392, 0.5, 1.84666),
    (7.127, 0.216, None),
    (59.243, 1.8, 1.69098),
    (-3.062, 6.02, None),
    (INF, 1.3, 1.5168),  # 10
    (INF, -0.0006584949, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6762890B2/embodiment-3")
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
