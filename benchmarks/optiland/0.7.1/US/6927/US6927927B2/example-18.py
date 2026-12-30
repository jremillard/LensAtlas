"""Miniature camera lens, 3 elements, 3.47 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.004587, 0.0029663, -0.0012412, -0.00094981),
    2: (0.0, -0.011631, 0.15359, -0.35362, 0.22705),
    4: (0.0, -0.12407, 0.087272, -0.30646, 0.23712),
    5: (0.0, 0.027864, 0.064946, -0.13857, 0.11579),
    6: (-0.86199, 0.36196, 0.16987, -0.10315, 0.081031),
    7: (-0.82587, 0.15173, 0.072208, -0.028908, 0.0074165),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.928, 1.028, 1.53048),  # 1
    (2.31, 0.478, None),
    (INF, 0.3, None),
    (8.421, 1.304, 1.53048),
    (-1.151, 0.655, None),  # 5
    (-0.468, 0.72, 1.5834),
    (-0.694, 0.3, None),
    (INF, 0.5, 1.5168),
    (INF, 0.6153783, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-18")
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
