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
    2: (-0.826, 0.0520281, 0.0195533, 4.53709e-09),
    5: (0.0, 0.0183732, -0.582134, 2.71473e-08),
    6: (0.0, 0.040393, -0.0524143, -2.98486e-07),
    7: (0.0, 0.024584, -0.0260973, -0.000747707),
    8: (0.0, 0.155028, 0.0645342, -0.000201409),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.084, 0.35, 1.5311),  # 1
    (0.626, 0.25, None),
    (INF, 0.06, None),
    (INF, 0.06, None),
    (1.967, 0.82, 1.5311),  # 5
    (-1.017, 0.12, None),
    (2.745, 0.65, 1.5311),
    (-1.87, 1.4, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10488634B2/table-18")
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
