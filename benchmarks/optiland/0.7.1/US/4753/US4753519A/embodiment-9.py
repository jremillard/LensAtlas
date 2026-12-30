"""Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 9. Optiland 0.7.1.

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
DISTANCE = 864.2991  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.16751, -2.52048e-07, 8.09602e-12, -2.47335e-14, 4.37007e-18),
    2: (0.0, -5.24989e-08, -1.52174e-11, -5.01162e-15, 2.51704e-18),
    5: (-6.99562, -6.05996e-06, 1.7979e-09, -2.98569e-13, -6.6397e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.082, 18.25, 1.494),  # 1
    (-368.449, 63.68, None),
    (212.436, 13.8, 1.662),
    (-143.305, 49.91, None),
    (-39.104, 3.56, 1.494),  # 5
    (INF, 2.78, 1.507),
    (INF, 6.56, 1.4),
    (INF, 7.28, 1.507),
    (-2091.731, 0.0, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4753519A/embodiment-9")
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
