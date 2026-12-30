"""Zoom viewfinder, angular magnification 0.5 to 0.9. Optiland 0.7.1.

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
    1: (4.543, 0.6),
    2: (2.347, 3.463),
    3: (1.287, 5.955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0026, -0.00070719, 6.9491e-05, -4.6367e-06, 3.6033e-07),
    4: (0.0224, 0.001365, 6.2164e-05, -4.4613e-06, 8.7558e-07),
    5: (-0.0095, 0.00014093, -0.00016475, 3.3235e-05, -2.3865e-06),
    6: (0.137, 0.00054346, -0.00020183, 4.8855e-05, -3.5161e-06),
    12: (-2.4686, -5.0973e-05, 5.0429e-07, 1.3346e-08, -5.2601e-10),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-7.0365, 1.0887, 1.58423),  # 1
        (17.6314, d2, None),
        (5.3151, 3.5185, 1.52542),
        (-9.3705, d4, None),
        (10.9092, 1.7583, 1.58423),  # 5
        (9.787, 0.9591, None),
        (INF, 10.8399, 1.52542),
        (INF, 1.465, None),
        (INF, -0.1, None),
        (9.0895, 20.1937, 1.52542),  # 10
        (INF, 1.3171, None),
        (14.3834, 2.7961, 1.49241),
        (-15.4463, 16.1201, None),
        (INF, 0.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6154314A/embodiment-14")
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
