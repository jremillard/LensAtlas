"""Wide-angle lens, 4 elements, 0.243 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.012  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -21.7175, -0.52221, 3490.34, -50009.1, 297516.0, -653848.0),
    4: (-1.50748, -10.5975, -3667.42, 122923.0, -1687170.0, 9080100.0, 0.0),
    5: (0.159887, -33.2148, -66.8936, -143281.0, 5573700.0, -66032200.0, 0.0),
    9: (-10.4828, -194.03, 18834.1, -1324190.0, 60256400.0, -1524690000.0, 16076400000.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.4335, 0.052, 1.51),  # 1
    (INF, 0.1, 1.51633),
    (INF, 0.01, 1.51),
    (0.089, 0.121, None),
    (0.2059, 0.044, 1.61915),  # 5
    (INF, 0.2, 1.51633),
    (INF, 0.12, 1.51633),
    (INF, 0.159, 1.51),
    (-0.1654, 0.005, None),
    (INF, 0.358, 1.51633),  # 10
    (INF, 0.079486, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12455436B2/example-11")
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
