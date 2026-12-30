"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.35  # no value depends on it
DISTANCE = 713.26  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 9.159437e-07, -9.989874e-12, -9.009157e-15, -1.575391e-17, 8.230552e-21, 2.327705e-25),
    2: (-1.0, 3.524965e-06, 9.116012e-10, 2.791581e-12, -1.326122e-15, -1.566026e-18, -2.746372e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (126.1051, 6.5, 1.491738),  # 1
    (22.0758, 32.80226, None),
    (-69.51, 3.5, 1.58913),
    (33.489, 36.78476, None),
    (193.0, 8.5, 1.833995),  # 5
    (-87.238, 1.0, None),
    (INF, 84.43506, None),
    (INF, 9.4331, None),
    (59.649, 4.0, 1.496998),
    (-22.786, 1.2, 1.833995),  # 10
    (91.44, 1.5, None),
    (1084.66, 3.2, 1.62229),
    (-38.15, 12.33184, None),
    (110.085, 4.0, 1.496998),
    (-39.875, 0.2, None),  # 15
    (32.324, 3.5, 1.52249),
    (156.48, 3.2, None),
    (INF, 3.0, 1.52249),
    (INF, 2.0, None),
    (INF, 25.0, 1.60738),  # 20
    (INF, 4.0, None),
    (INF, 3.0, 1.5094),
    (INF, 0.48071, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-7")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
