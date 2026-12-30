"""Miniature camera lens, 3 elements, 3.909 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0071083, 0.0083355, -0.0043965, 0.0015236),
    2: (0.0, 0.0048178, 0.077795, -0.11808, 0.082135),
    4: (0.0, -0.067192, 0.0075859, -0.045131, -0.0015867),
    5: (0.0, 0.057645, 0.0064121, -0.012843, 0.027561),
    6: (-0.84851, 0.34428, 0.14586, -0.13119, 0.071148),
    7: (-0.80786, 0.13217, 0.045573, -0.02342, 0.0052064),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.946, 1.063, 1.53048),  # 1
    (2.908, 0.461, None),
    (INF, 0.369, None),
    (25.898, 1.214, 1.53048),
    (-1.222, 0.719, None),  # 5
    (-0.512, 0.864, 1.5834),
    (-0.791, 0.3, None),
    (INF, 0.5, 1.5168),
    (INF, 0.4897262, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-21")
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
