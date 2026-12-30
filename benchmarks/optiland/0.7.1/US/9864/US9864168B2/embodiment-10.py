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
    2: (0.0, -0.04, -0.0683, -0.403),
    3: (0.0, -0.101, 0.149, 0.0),
    4: (0.0, -0.394, 0.939, 0.0),
    5: (0.0, -0.219, 0.731, 0.0),
    6: (0.0, -0.777, -2.24, 0.0),
    7: (0.0, -1.16, -0.659, 0.0),
    8: (0.0, -3.44, 0.173, 0.0),
    9: (0.0, -3.14, 5.57, -5.71),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.279, None),  # 1
    (0.947, 0.606, 1.536),
    (-2.87, 0.05, None),
    (13.0, 0.24, 1.6175),
    (1.22, 0.63, None),  # 5
    (5.35, 0.24, 1.6175),
    (0.973, 0.384, None),
    (-2.45, 0.24, 1.536),
    (-10.4, 0.1, None),
    (INF, 0.21, 1.5085),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-10")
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
