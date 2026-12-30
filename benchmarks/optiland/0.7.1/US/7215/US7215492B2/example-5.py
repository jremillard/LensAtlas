"""Miniature camera lens, 4 elements, 4.66 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (5.1365, -0.012067, 0.0093737, -0.014221, 0.0, 0.0),
    2: (23.56, 0.020077, 0.025515, 0.0, 0.0, 0.0),
    3: (1.4859, -0.052756, 0.024346, -0.0010665, 0.0, 0.0),
    4: (-7.2873, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (14.682, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.0191, -0.04646, 0.015768, -0.0039148, 0.00033516, 5.9729e-05),
    7: (-50.0, -0.036168, 0.0094106, -0.0022497, 0.00016496, 7.8825e-06),
    8: (-8.4369, -0.02584, 0.0053547, -0.00083927, 5.5983e-05, -8.7958e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.096, 0.74, 1.58913),  # 1
    (12.11, 0.5, None),
    (8.08, 0.6, 1.583),
    (2.507, 0.31, None),
    (8.432, 1.81, 1.5318),  # 5
    (-1.255, 0.54, None),
    (-7.649, 0.7, 1.583),
    (1.78, 1.0, None),
    (INF, 0.5, 1.51633),
    (INF, 0.187162, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215492B2/example-5")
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
out["bf"] = focus(lens)
print(json.dumps(out))
