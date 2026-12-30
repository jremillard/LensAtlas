"""Zoom viewfinder, angular magnification 0.4 to 1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (1.74, 10.95, 0.96),
    2: (5.98, 1.4, 6.26),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, 0.00018485, -5.8473e-07),
    3: (-2.0, 0.0010167, -2.2945e-05),
    6: (0.0, 0.0008942, -1.8793e-06),
    14: (0.0, 3.1153e-05, 2.1175e-07),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (14.264, 2.99, 1.49176),  # 1
        (-17.752, d2, None),
        (-5.546, 1.2, 1.58547),
        (8.123, d4, None),
        (9.172, 2.6, 1.49176),  # 5
        (-7.991, d6, None),
        (-24.027, 26.42, 1.49176),
        (INF, 0.5, None),
        (12.309, 2.2, 1.49176),
        (INF, 4.0, None),  # 10
        (INF, 31.0, 1.49176),
        (INF, 2.0, None),
        (25.758, 2.5, 1.49176),
        (-29.461, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6035145A/embodiment-2")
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
out["fe"] = focal_length(build(table[10:14], first=11))
out["fo_1"] = focal_length(build(table[0:9], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:9], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
print(json.dumps(out))
