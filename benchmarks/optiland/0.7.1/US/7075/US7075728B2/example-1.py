"""Camera lens, 2 elements, 2.13 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (46.038, -0.48474, 2.0762, -38.357, 213.66, -545.62),
    2: (-0.21811, 0.1856, -0.68246, 1.5545, -2.0374, 0.96937),
    3: (-0.85731, 1.2186, -1.3296, 6.3495, -14.04, 12.34),
    4: (-0.9295, 0.49761, -0.23614, 0.66119, -0.79489, 0.3276),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.433, 1.1, 1.53175),  # 1
    (-0.774, 0.59, None),
    (-0.347, 0.5, 1.583),
    (-0.568, 0.3, None),
    (INF, 0.3, 1.51633),  # 5
    (INF, 0.41, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7075728B2/example-1")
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
