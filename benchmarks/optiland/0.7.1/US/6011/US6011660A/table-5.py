"""Miniature camera lens, 2 elements, 4.99 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0022159, 1.42077e-06, -2.95315e-10, -6.99357e-13),
    2: (0.0, 0.00290113, 5.41565e-08, -4.32572e-10, -7.19208e-13),
    3: (0.0, 0.00174368, 1.40212e-07, -5.18379e-10, -8.51504e-13),
    4: (0.0, 0.0044244, -3.29142e-07, -5.32774e-10, -8.60849e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-5.077, 4.9, 1.49217),  # 1
    (-3.872, 0.1, None),
    (4.039, 4.6, 1.49217),
    (9.616, 1.0, None),
    (INF, 0.8, 1.51825),  # 5
    (INF, 1.482977, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011660A/table-5")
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
# From surface 4, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[3:-1])
print(json.dumps(out))
