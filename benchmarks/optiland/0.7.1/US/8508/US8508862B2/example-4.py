"""Camera lens, 4 elements, 4.45 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    8: (-0.046963839, -0.0004830080884, 0.003054113665, 0.0003710340621, -0.001072789356, 0.001570986744, -0.0008252176837, 0.0002023334916, -1.494283234e-05),
    9: (-9.993034151, -0.0004717932764, 0.00490758825, 0.001115071662, -0.0003344862971, -0.0009715759839, 0.002117567352, -0.001181394083, 0.0002356282869),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-15.0219, 0.9, 1.58913),  # 1
    (2.8336, 2.266, None),
    (INF, 0.216, None),
    (6.4202, 3.0, 1.883),
    (-6.3159, 0.934, None),  # 5
    (-4.7096, 0.732, 1.92286),
    (82.2091, 0.2, None),
    (5.1718, 2.0, 1.69098),
    (-8.3348, 5.663, None),
    (INF, 0.2, 1.5168),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
