"""Camera lens, 3 elements, 25 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.54248, 0.000305867, 1.69311e-06, -5.7716e-08, 4.54106e-08),
    5: (-0.28132, 0.000615839, 6.33051e-06, -1.18394e-07, 2.61302e-09),
    6: (-0.05598, 0.000751297, 1.12307e-06, -9.11494e-08, 1.20825e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.462, 2.41, 1.492),  # 1
    (8.067, 2.71, None),
    (INF, 2.29, None),
    (68.231, 4.25, 1.492),
    (-6.326, 2.86, None),  # 5
    (-8.514, 1.6, 1.492),
    (40.825, 12.79653, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7110189B2/example-16")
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
