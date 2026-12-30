"""Small wide-angle lens, 3 elements, 1.24 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.01126, 0.003624, 0.002353, -0.0005696),
    2: (-3.878, -0.008422, -0.03357, 0.07859, -0.03712),
    3: (0.4022, -0.01478, 0.004768, 0.04414, -0.03131),
    6: (0.0282, -0.1759, 0.1753, -2.536, 7.378),
    7: (-1.4571, 0.09776, -0.0005552, 0.0296, 0.03433),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-2.992, 0.7, 1.5251),  # 1
    (1.645, 0.1, None),
    (2.147, 2.616, 1.6073),
    (3.053, 0.05, None),
    (INF, 0.05, None),  # 5
    (1.028, 2.553, 1.5251),
    (-1.038, 0.79, None),
    (INF, 0.3, 1.5163),
    (INF, 0.275, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7471465B2/example-3")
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
