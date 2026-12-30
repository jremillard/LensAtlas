"""Miniature camera lens, 3 elements, 4.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (14.3365, -0.0914011, 0.0839441, -0.53414, 0.509483),
    3: (-4.5319, -0.282355, 0.246895, -0.220146, 0.072141),
    4: (-1.94437, -0.0800758, 0.189855, -0.188017, 0.0822559),
    5: (-3.39972, 0.0192261, 0.0302203, -0.0131812, 0.00223192),
    6: (-5.99275, 0.00483485, -0.000320884, 5.19715e-05, -2.65021e-06),
    7: (-45.8361, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (4.48, 1.3, 1.6097),
    (-1.184, 0.35, None),
    (-0.736, 1.0, 1.6932),
    (-4.513, 0.51, None),  # 5
    (1.9, 1.45, 1.49171),
    (14.643, 0.5, None),
    (INF, 0.75, 1.51633),
    (INF, 1.028327, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-8")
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
