"""Camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.3013, 0.02864, 0.7652, -5.27, 27.36, -82.98, 113.8),
    4: (12.26, 0.05674, 0.5807, -9.555, -7.038, 323.4, -1045.0),
    5: (8.347, 0.3443, -1.202, 0.2433, -0.489, 0.0, 0.0),
    9: (-41.69, 0.0885, -0.8152, 1.359, -0.9521, 0.3136, -0.04176),
    12: (-34.29, 0.007345, -0.1608, 0.08299, -0.01406, -0.006955, 0.003822),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.874, 0.232, 1.52),  # 1
    (INF, 0.4, 1.474),
    (INF, 0.05, 1.55),
    (1.846, 0.279, None),
    (-4.004, 0.05, 1.52),  # 5
    (INF, 0.4, 1.474),
    (INF, 0.0, None),
    (INF, 0.05, None),
    (1.72, 0.16, 1.52),
    (INF, 0.4, 1.474),  # 10
    (INF, 0.196, 1.55),
    (2.093, 0.432, None),
    (INF, 0.4, 1.516),
    (INF, 0.076, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456564B2/table-33")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
