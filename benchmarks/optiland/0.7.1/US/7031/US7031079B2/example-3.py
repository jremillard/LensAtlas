"""Camera lens, 3 elements, 4.212 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.58856, 0.0085264, 0.0061779, -0.0018563, -0.0012302),
    2: (15.0, -0.0094292, -0.039468, 0.043553, -0.01937),
    4: (0.9571, -0.02236, -0.2389, 0.29336, 0.36819),
    5: (-0.933821, 0.059525, -0.070445, 0.015571, 0.0054156),
    6: (0.2482, -0.14933, 0.056598, -0.0076101, -2.4802e-05),
    7: (-7.0, -0.074292, 0.0064193, 0.0015186, -0.00029432),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.823, 1.195, 1.48749),  # 1
    (17.003, 0.3, None),
    (INF, 0.575, None),
    (-1.231, 1.371, 1.53048),
    (-0.881, 0.1, None),  # 5
    (4.98, 0.749, 1.5834),
    (1.193, 0.5, None),
    (INF, 0.5, 1.5168),
    (INF, 0.625943, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7031079B2/example-3")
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
