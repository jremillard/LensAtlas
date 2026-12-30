"""Camera lens, 2 elements, 2.879 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.914, 0.05612, -0.004885, -0.0008339, 0.00414),
    2: (1.053, 0.148, 0.03708, -0.1625, 0.4518),
    5: (1082.0, -0.01334, -0.011, -0.03116, 0.04231),
    6: (-0.5559, -0.00734, 0.0164, -0.02368, 0.005129),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.6, 0.8, 1.491),  # 1
    (1.09, 0.72, None),
    (INF, 0.2, None),
    (INF, 0.44, None),
    (-34.7, 0.99, 1.491),  # 5
    (-1.14, 0.16, None),
    (INF, 2.0, None),
    (INF, 1.2, 1.52),
    (INF, 0.9288735, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6449105B1/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["element_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[4]
out["element_2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
print(json.dumps(out))
