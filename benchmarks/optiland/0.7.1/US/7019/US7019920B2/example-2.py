"""Phone camera lens, 2 elements, 2.11 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-9.586, 0.55244, -0.382047, 0.0, 0.0),
    3: (0.0, -0.893098, 1.46738, -1.41918, 0.0),
    4: (-0.966, -0.308689, 0.408271, -0.304827, 0.0),
    5: (0.0, 0.340201, -0.123074, -0.0372971, -0.0413645),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.25, None),  # 1
    (1.08, 0.6, 1.52542),
    (0.872, 0.16, None),
    (0.872, 0.7, 1.52542),
    (22.968, 0.5, None),  # 5
    (INF, 0.7, 1.51633),
    (INF, 0.275692, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7019920B2/example-2")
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
