"""Wide projection lens for a liquid crystal television, 21.7 mm, table 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.555  # um
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.66671, 9.056717e-06, -6.141192e-09, 1.298421e-12, 7.969922e-16),
    2: (0.5, 9.701383e-06, -4.700787e-09, -1.107547e-11, 8.994763e-15),
    18: (-45.3169, -1.7912986e-05, 2.3356823e-09, 5.267746e-11, -5.079977e-14),
    19: (0.598261, 1.267814e-05, 2.0820712e-09, 2.594471e-11, -1.146374e-14),
    20: (4.485518, 3.756551e-05, -4.0091649e-08, 2.422088e-11, 3.862568e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.14, 4.55, 1.49291),  # 1
    (37.0, 10.143, None),
    (75.0, 3.0, 1.51827),
    (26.0, 5.7, None),
    (36.21, 3.0, 1.51827),  # 5
    (21.3, 13.3, None),
    (-325.87, 2.7, 1.51827),
    (480.0, 6.69, None),
    (46.195, 5.7, 1.81087),
    (-180.0, 3.4, None),  # 10
    (-79.108, 3.5, 1.83853),
    (-42.223, 8.711, None),
    (-30.0, 3.0, 1.85306),
    (31.07, 17.0, 1.6991),
    (-45.587, 1.4614, None),  # 15
    (52.183, 18.0, 1.62229),
    (-87.592, 12.604, None),
    (175.0, 5.7, 1.49291),
    (-39.235, 6.6893, None),
    (-70.0, 5.1, 1.49291),  # 20
    (500.0, 0.0, 1.44671),
    (INF, 8.0, 1.44671),
    (INF, 1.6, 1.51827),
    (INF, 6.0, 1.44671),
    (INF, 4.1, 1.46579),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6573950B1/table-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
