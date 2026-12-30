"""Close-up lens with a prism, 3 elements, 1.5 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.074  # no value depends on it
DISTANCE = 15.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-211.088, -0.00128544, 0.00238331, 0.0),
    7: (-11.696, 0.015438, -0.00152099, 0.0),
    8: (-1.025, 0.0373843, -0.00519955, 0.0005),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-42.268, 1.0, 1.51633),  # 1
    (1.743, 1.38, None),
    (-9.496, 2.0, 1.52542),
    (INF, 2.0, 1.52542),
    (-3.73, 0.2, None),  # 5
    (INF, 1.76, None),
    (3.884, 6.78, 1.52542),
    (-1.697, 1.13, None),
    (INF, 0.5, 1.51633),
    (INF, 0.45, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7385769B2/example-4")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["f_860nm"] = None  # this program cannot calculate it
print(json.dumps(out))
