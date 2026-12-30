"""Wide-angle lens, 3 elements, 1.0062 mm, f/4.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (-0.6, 0.0, 0.0),
    3: (0.0, -0.0872553, -0.137801),
    8: (0.0, 0.00374746, 0.00566228),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (63.524, 0.48, 1.5311),  # 1
    (0.763, 0.87, None),
    (1.789, 1.03, 1.636),
    (-5.059, 0.19, None),
    (INF, 0.07, None),  # 5
    (INF, 0.27, None),
    (4.575, 0.81, 1.5311),
    (-1.094, 1.53, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10634884B2/table-2")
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
