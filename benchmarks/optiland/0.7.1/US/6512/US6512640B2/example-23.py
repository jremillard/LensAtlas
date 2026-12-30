"""Coupling lens and objective for optical discs, NA 0.85, 405 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 3.342  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.270078, 0.000425585, -0.000968014, 0.000315494, -9.70417e-05, 0.0, 0.0, 0.0),
    4: (-0.682004, 0.0180213, 0.00368416, 0.00140365, 0.000342876, -3.11534e-05, 0.000103341, 1.41728e-05),
    5: (-29.37378, 0.297543, -0.423018, 0.295535, -0.082929, -0.000252257, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.926, 1.6, 1.91409),  # 1
    (2.024, 2.2, 1.71548),
    (-3.518, 5.0, None),
    (1.175, 2.602, 1.5253),
    (-1.042, 0.357, None),  # 5
    (INF, 0.1, 1.6195),
    (INF, -0.0006892, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6512640B2/example-23")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
