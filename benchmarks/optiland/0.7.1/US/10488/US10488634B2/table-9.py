"""Wide-angle lens, 3 elements, 1 mm, f/3.5. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.899, 0.000977892, -0.00506002, -0.000674103),
    5: (0.0, 0.00154212, -0.00597042, -0.167049),
    6: (0.0, 0.0288841, -0.000418197, -0.000611254),
    7: (0.0, 0.00146958, 3.50809e-05, 8.51036e-06),
    8: (0.0, 0.0514758, 0.0149594, -9.56756e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.315, 0.43, 1.635),  # 1
    (0.722, 0.7, None),
    (INF, 0.08, None),
    (INF, 0.07, None),
    (4.325, 1.37, 1.5311),  # 5
    (-1.318, 0.14, None),
    (4.333, 0.92, 1.5311),
    (-2.231, 1.92, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10488634B2/table-9")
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
