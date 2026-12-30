"""Zoom viewfinder with a picture inside, 7 elements, 0.429 to 1.663 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (11.2714, 1.6105, 7.6649),
    2: (6.9682, 8.4616, 5.117),
    3: (3.2721, 16.2351, 1.0397),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.2993, 5.71536e-05, -1.74731e-06, 9.48321e-09),
    3: (-0.2562, -1.82646e-05, -1.79005e-06, 5.13165e-09),
    4: (-0.02, 0.0001472, -1.56976e-06, 1.27897e-08),
    5: (0.2127, 0.00054127, -3.32639e-05, 5.81147e-07),
    6: (-0.0433, -0.000109499, -2.68424e-05, 6.74415e-07),
    8: (0.1546, 0.000200697, -1.61566e-06, -3.13569e-09),
    9: (0.0164, 6.95918e-05, -2.13186e-06, 0.0),
    12: (0.0, -0.000454314, -3.43968e-06, 0.0),
    15: (0.0, 4.97954e-05, 1.10003e-07, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (107.4567, 1.0, 1.58423),  # 1
        (10.2589, d2, None),
        (10.2029, 4.4631, 1.52542),
        (-20.4728, d4, None),
        (-9.3096, 1.0, 1.58425),  # 5
        (10.3604, d6, None),
        (16.9815, 9.9, 1.52542),
        (-13.8071, 0.5, None),
        (15.6162, 22.4902, 1.52542),
        (INF, 2.3198, None),  # 10
        (INF, 3.808, None),
        (24.6624, 15.9445, 1.52542),
        (-144.7239, 2.0644, None),
        (37.1434, 4.1276, 1.52542),
        (-14.1033, 16.7947, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6671461B2/example-15")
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
table = rows(*POSITIONS[1])
out["objective_1"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[2])
out["objective_2"] = focal_length(build(table[0:10], first=1))
table = rows(*POSITIONS[3])
out["objective_3"] = focal_length(build(table[0:10], first=1))
out["angular_magnification_1"] = None  # this program cannot calculate it
out["fe"] = None  # this program cannot calculate it
out["angular_magnification_2"] = None  # this program cannot calculate it
out["angular_magnification_3"] = None  # this program cannot calculate it
print(json.dumps(out))
