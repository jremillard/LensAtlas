"""Near-infrared lens, 4 elements, 3.9999 mm, f/2.8. Optiland 0.7.1.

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
    2: (0.0, -0.0316, -0.0523, -0.419),
    3: (0.0, -0.114, 0.149, 0.0),
    4: (0.0, -0.418, 0.929, 0.0),
    5: (0.0, -0.18, 0.758, 0.0),
    6: (0.0, -0.442, -2.45, 0.0),
    7: (0.0, -0.89, -0.412, 0.0),
    8: (0.0, -3.81, 2.65, 0.0),
    9: (0.0, -3.48, 7.53, -9.47),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.279, None),  # 1
    (0.953, 0.61, 1.536),
    (-2.83, 0.05, None),
    (19.1, 0.24, 1.6175),
    (1.23, 0.648, None),  # 5
    (3.54, 0.24, 1.536),
    (0.832, 0.363, None),
    (-2.21, 0.24, 1.536),
    (-11.2, 0.1, None),
    (INF, 0.21, 1.5085),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-9")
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
