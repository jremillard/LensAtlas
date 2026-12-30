"""Camera lens, 4 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0078, 1.3713, -2.5627, 1.5493, 21.276),
    2: (-1.1836, 0.8289, -1.487, -14.19, 105.25),
    6: (-3.1934, 1.5808, -7.6329, 22.96, -109.53),
    7: (-0.9058, 2.2712, -2.8133, 9.0543, 17.471),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-0.3802, 0.287, 1.58362),  # 1
    (-0.4294, 0.307, None),
    (INF, 0.071, None),
    (-36.2435, 0.634, 1.43875),
    (-0.523, 0.181, None),  # 5
    (-1.6085, 0.272, 1.58362),
    (-2.2493, 0.711, None),
    (INF, 0.1, 1.5168),
    (INF, 0.00455193, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6775072B2/example-2")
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
