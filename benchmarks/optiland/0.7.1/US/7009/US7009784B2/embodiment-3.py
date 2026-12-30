"""Small camera lens, 4 elements, 4.9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-268500.0, -0.062047, 0.0028252),
    2: (0.66594, -0.01231, -0.00053142),
    4: (7.5902, 0.046552, -0.0023834),
    5: (0.0, -0.0048378, -0.0075951),
    6: (-0.80643, 0.22939, -0.037555),
    7: (-0.8958, 0.095163, 0.0064385),
    8: (-10.5, 6.7626e-05, 0.0),
    9: (-0.0, 0.00063357, -0.00071839),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-193.36, 0.69, 1.5831),  # 1
    (-3.28, 0.05, None),
    (INF, 0.08, None),
    (4.47, 0.64, 1.5256),
    (11.35, 0.92, None),  # 5
    (-0.78, 0.5, 1.5839),
    (-1.38, 0.05, None),
    (2.84, 2.0, 1.5256),
    (231.45, 2.09, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009784B2/embodiment-3")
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
