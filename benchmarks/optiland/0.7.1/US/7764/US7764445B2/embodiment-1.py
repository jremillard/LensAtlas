"""Camera lens, 3 elements, 1.343 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.067  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-14.2594, 0.5923, 3.2874, -7.8026),
    5: (-10.8461, 0.0399, 0.4377, -0.3847),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8645, 0.166, 1.59),  # 1
    (INF, 0.4, 1.52),
    (INF, 0.123, 1.48),
    (0.7106, 0.1, None),
    (0.7466, 0.224, 1.59),  # 5
    (INF, 0.4, 1.52),
    (INF, 0.47, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764445B2/embodiment-1")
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
