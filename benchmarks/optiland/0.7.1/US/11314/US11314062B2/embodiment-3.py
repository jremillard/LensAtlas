"""Dot projector lens, 3 lenses, 4.2 mm, NA 0.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.715, -0.458, 4.93, -19.8, 40.6, -35.2),
    2: (2.226, -0.859, 4.69, -29.5, 68.1, -58.8),
    3: (-2.965, -8.18, 19.6, -191.0, 1320.0, 0.0),
    4: (-46.31, -2.03, 11.2, -17.9, 99.5, -295.0),
    5: (-78.787, -0.00553, -0.101, 0.0538, 0.322, -0.273),
    6: (-0.263, 0.022, 0.0387, -0.158, 0.207, -0.03),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.647, 0.524, 1.616),  # 1
    (1.412, 0.592, None),
    (-0.726, 0.17, 1.616),
    (1.232, 0.773, None),
    (21.774, 0.641, 1.616),  # 5
    (-1.054, 0.4, None),
    (INF, 300.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11314062B2/embodiment-3")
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
