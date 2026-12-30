"""Camera lens, 3 elements, 1.41 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.16, -0.0803, 0.0, 0.0),
    4: (-20.6679, 1.1443, -0.3321, -2.1492),
    5: (-12.3249, 0.2591, -0.1614, 0.0952),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.9178, 0.11, 1.59),  # 1
    (INF, 0.4, 1.52),
    (INF, 0.15, 1.48),
    (0.6762, 0.105, None),
    (0.7212, 0.22, 1.59),  # 5
    (INF, 0.4, 1.52),
    (INF, 0.55, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7764445B2/embodiment-2")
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
