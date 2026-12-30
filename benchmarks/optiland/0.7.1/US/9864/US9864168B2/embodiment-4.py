"""Near-infrared lens, 4 elements, 1.0588 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 1.19, -4.8, 13.6),
    4: (0.0, 0.208, 0.0, 0.0),
    5: (0.0, -3.58, 0.0, 0.0),
    6: (0.0, 0.028, 0.0, 0.0),
    7: (0.0, 0.0364, 0.0, 0.0),
    8: (0.0, -0.373, 0.0384, 0.0),
    9: (0.0, 0.529, -0.475, 0.267),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.35, 1.6175),  # 1
    (-1.02391, 0.0, None),
    (INF, 0.02, None),
    (0.604434, 0.3, 1.6175),
    (0.367997, 0.195861, None),  # 5
    (-0.52892, 0.3, 1.6175),
    (-0.76577, 0.05, None),
    (0.76423, 0.5, 1.6175),
    (-1.40872, 0.4, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-4")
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
