"""Disc objective of two lenses, NA 0.87, 1.15 mm, table 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.635  # um
STOP = 1
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.15175, -0.0351418, -0.0170891, -0.00360726, 0.000744766, -0.00170337, -0.0108452),
    2: (49.948, 0.00930169, -0.00352835, -0.0169634, -0.0293743, -0.0210303, 0.0282409),
    3: (-0.158917, 0.127791, -0.02939, 0.152007, -0.0713059, -4.07821, -4.21999e-07),
    4: (-653.58461, -0.87178, -1.39204, 142.4, -886.033, 1.39585e-13, 1.3948e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.20427, 1.079421, 1.494122),  # 1
    (16.78714, 0.196694, None),
    (0.71596, 0.877974, 1.494122),
    (-1.50236, 0.1, None),
    (INF, 0.1, 1.533),  # 5
    (INF, 0.0, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6058095A/table-9")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
