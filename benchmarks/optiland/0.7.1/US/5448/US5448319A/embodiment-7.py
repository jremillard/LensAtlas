"""Camera lens, 4 elements, 7 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.0026402, 0.0002615, -0.00014781),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.7055, 1.0, 1.53172),  # 1
    (2.6299, 1.2, None),
    (INF, 6.7, 1.8061),
    (INF, 0.2, None),
    (INF, 0.6675, None),  # 5
    (18.3361, 4.5751, 1.6968),
    (-7.9655, 3.2547, None),
    (24.5187, 4.8727, 1.51633),
    (-4.1973, 1.0148, 1.80518),
    (-9.8875, 1.0, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 4.4, 1.54771),
    (INF, 0.6, None),
    (INF, 1.31, 1.48749),
    (INF, 0.999824, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5448319A/embodiment-7")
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
