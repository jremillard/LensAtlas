"""Wide-angle lens, 4 elements, 1.03 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    4: (-0.9631, -0.0304, -0.0219, 0.0126, 0.00754, 0.00417, 0.000423, -0.000752, -0.000925),
    5: (-1.0, -0.043, 0.0493, -0.00593, 0.00809, -0.00327, -0.0018, -0.000395, 0.000462),
    6: (-1.0, -0.0933, 0.209, 0.14, -0.201, -0.521, -0.576, 0.233, 2.68),
    8: (-1.0, -0.0609, 0.01, 0.0248, 0.036, 0.0167, -0.0161, -0.0391, -0.0139),
    9: (-1.0, -0.0467, 0.0898, -0.0223, -0.0235, 0.0101, 0.0067, 0.00166, -0.00174),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.2, 1.58),  # 1
    (500.0, 0.15, None),
    (200.0, 1.2, 1.53),
    (0.77, 1.62, None),
    (1.65, 2.12, 1.61),  # 5
    (6.78, 0.15, None),
    (INF, 0.22, None),
    (3.91, 2.0, 1.53),
    (-1.2, 1.0, None),
    (INF, 0.5, 1.52),  # 10
    (INF, 0.48, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8184384B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[8:-1])
print(json.dumps(out))
