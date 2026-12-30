"""Miniature camera lens, 3 elements, 5.413 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.76417, 0.0042634, 0.00070946, 8.3522e-05, 2.2563e-05),
    2: (12.08, 0.0076363, -0.00096051, 0.0012099, -0.0003228),
    4: (0.4778, 0.004658, -0.04859, 0.029449, -0.003594),
    5: (-0.45129, -0.03136, 0.0095481, -0.0021117, 0.00074248),
    6: (-0.964124, -0.060741, 0.013571, -0.00098325, -4.9719e-05),
    7: (-6.4011, -0.017861, 0.0001654, 0.00011796, -1.0468e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.262, 1.267, 1.53048),  # 1
    (20.506, 0.605, None),
    (INF, 1.011, None),
    (-2.627, 1.329, 1.53048),
    (-1.75, 0.1, None),  # 5
    (6.747, 1.769, 1.5834),
    (2.711, 0.5, None),
    (INF, 0.5, 1.5168),
    (INF, 0.9262256, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-16")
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
