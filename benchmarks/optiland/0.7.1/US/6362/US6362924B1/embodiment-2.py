"""Zoom viewfinder, angular magnification 0.413 to 1.359. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (13.6633, 1.0759, 9.9705),
    2: (4.3465, 10.2612, 10.102),
    3: (1.1056, 2.9243, 20.6798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.642426, 0.00025052, -1.6542e-07, -3.886e-11, -4.3582e-14),
    3: (-2.313504, -0.00033236, 8.8114e-08, -6.2886e-11, -5.1066e-15),
    5: (-0.042991, -0.00015251, -3.6057e-07, -1.0453e-10, -1.5191e-14),
    8: (-1.52186, -7.5011e-05, -7.0924e-07, 7.8646e-09, -6.5998e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 9: radius, thickness, index."""
    return [
        (-9.6366, 0.85, 1.58364),  # 1
        (79.9044, d2, None),
        (22.8102, 2.55, 1.49023),
        (-8.084, d4, None),
        (6.0636, 3.8569, 1.49023),  # 5
        (5.0458, d6, None),
        (22.015, 28.2625, 1.49023),
        (-9.4383, 17.0, None),
        (INF, 0.0, None),  # 9
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6362924B1/embodiment-2")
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
out["fo_1"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[2])
out["fo_2"] = focal_length(build(table[0:6], first=1))
table = rows(*POSITIONS[3])
out["fo_3"] = focal_length(build(table[0:6], first=1))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
