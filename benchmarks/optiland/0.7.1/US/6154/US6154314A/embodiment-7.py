"""Zoom viewfinder, angular magnification 0.56 to 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (5.8026, 0.6),
    2: (2.9326, 3.3364),
    3: (1.5453, 5.7745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0298, -0.00098558, -1.9652e-05, 1.6763e-06, -2.2067e-07),
    4: (0.0218, 0.00026191, -1.7595e-05, 5.3141e-07, -7.1628e-08),
    5: (-0.0137, 3.1514e-05, 5.4653e-06, 9.4575e-06, -1.66e-06),
    6: (0.1181, 2.8536e-05, 5.0435e-05, 2.344e-05, -4.4028e-06),
    12: (-2.0058, -0.00021032, 4.1111e-06, -8.3856e-08, 6.3382e-10),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-8.8954, 1.0, 1.58423),  # 1
        (16.161, d2, None),
        (8.1551, 4.2737, 1.52542),
        (-6.9596, d4, None),
        (6.7865, 1.4674, 1.58423),  # 5
        (5.843, 0.92, None),
        (INF, 12.0, 1.52542),
        (INF, 1.6179, None),
        (INF, -0.1, None),
        (10.373, 18.5, 1.52542),  # 10
        (INF, 0.6557, None),
        (15.131, 3.0591, 1.49241),
        (-11.9141, 15.92, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6154314A/embodiment-7")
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
out["fr"] = focal_length(build(table[11:13], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
