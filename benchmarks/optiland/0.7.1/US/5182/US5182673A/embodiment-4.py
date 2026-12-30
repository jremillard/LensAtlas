"""Zoom lens, 9 elements, 36.499 to 101.993 mm, f/2.9 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (28.22, 7.213207),
    2: (11.568, 16.97413),
    3: (0.919, 34.41951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.008267, -1.348746e-05, -6.19093e-08, -1.977751e-10, -2.7733e-13),
    17: (1.285372, 5.394611e-07, -4.647639e-08, 4.028286e-10, -7.52923e-13),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-67.412, 0.815, 1.863),  # 1
        (35.934, 0.925, None),
        (38.182, 3.441, 1.84666),
        (366.434, d4, None),
        (20.555, 5.581, 1.603),  # 5
        (-41.043, 0.803, 1.7725),
        (-102.177, 1.621, None),
        (INF, 0.8, None),
        (24.46, 3.143, 1.48749),
        (-157.363, 0.671, None),  # 10
        (-44.969, 0.897, 1.874),
        (18.177, 0.461, None),
        (18.583, 9.994, 1.5263),
        (-24.705, 18.06, None),
        (-15.238, 3.09, 1.755),  # 15
        (48.195, 4.294, 1.84666),
        (-118.121, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
