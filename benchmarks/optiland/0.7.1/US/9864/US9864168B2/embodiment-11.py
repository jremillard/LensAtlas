"""Near-infrared lens, 4 elements, 3.9999 mm, f/2.802. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0344, -0.0586, -0.409),
    3: (0.0, -0.106, 0.145, 0.0),
    4: (0.0, -0.401, 0.92, 0.0),
    5: (0.0, -0.177, 0.764, 0.0),
    6: (0.0, -0.388, -2.4, 0.0),
    7: (0.0, -0.736, -0.649, 0.0),
    8: (0.0, -3.43, 1.47, 0.0),
    9: (0.0, -3.02, 6.15, -7.76),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.279, None),  # 1
    (0.951, 0.608, 1.536),
    (-2.84, 0.05, None),
    (15.8, 0.24, 1.6175),
    (1.23, 0.638, None),  # 5
    (5.08, 0.24, 1.536),
    (0.938, 0.374, None),
    (-1.78, 0.24, 1.6175),
    (-5.18, 0.1, None),
    (INF, 0.21, 1.5085),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-11")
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
