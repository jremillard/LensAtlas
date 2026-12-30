"""Miniature camera lens, 3 elements, 2.83 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-6.6053, 1.1065, -2.7779, 9.5382, -20.583, 21.053),
    2: (6.3943, -0.1206, 0.8871, -7.2317, 26.998, -48.299),
    3: (30.0, -0.38566, 0.78652, -1.5453, -1.4492, 1.063),
    4: (-24.984, -0.53309, 1.4921, -2.3345, 1.9748, -0.71316),
    5: (-11.971, -0.24891, 0.14648, -0.012947, -0.011046, 0.0022871),
    6: (-18.355, -0.085743, -0.024501, 0.016543, -0.005474, 0.00090511),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.914, 0.65, 1.58913),  # 1
    (1.53, 0.26, None),
    (47.235, 0.5, 1.80518),
    (2.897, 0.25, None),
    (1.343, 0.8, 1.58913),  # 5
    (1.934, 0.3, None),
    (INF, 0.4, 1.51633),
    (INF, 0.186631, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7602560B2/example-1")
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
