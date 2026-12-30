"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 2. Optiland 0.7.1.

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
DISTANCE = 843.0473  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.415551, -1.88229e-07, 4.77615e-11, -2.42754e-14, 1.71915e-18),
    2: (0.0, 6.49126e-08, 3.13528e-11, -1.23574e-14, 8.4526e-19),
    5: (-3.08905, -4.68538e-06, 1.43842e-09, -6.47043e-13, 1.64181e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (86.679, 17.8, 1.494),  # 1
    (-3300.094, 56.57, None),
    (164.967, 13.46, 1.662),
    (-199.638, 53.5, None),
    (-52.085, 3.47, 1.494),  # 5
    (INF, 6.85, 1.4),
    (INF, 9.81, 1.507),
    (-2040.0, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-2")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
