"""Miniature camera lens, 4 elements, 4.67 mm, f/3.6. Optiland 0.7.1.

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
    1: (5.6027, -0.022016, 0.012881, -0.01724, 0.0, 0.0),
    2: (50.0, -0.0063364, 0.015278, 0.0, 0.0, 0.0),
    3: (50.0, -0.070297, 0.023018, -0.0016548, 0.0, 0.0),
    4: (-17.846, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (37.227, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.7663, -0.054118, 0.015337, -0.0034802, 0.00052167, 2.3861e-06),
    7: (-1.7611, -0.083633, 0.016505, -0.0017409, 8.9416e-05, -1.227e-06),
    8: (-3.6722, -0.046783, 0.088083, -0.001135, 7.934e-05, -2.4483e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.4, 0.95, 1.58913),  # 1
    (-48.443, 0.65, None),
    (-16.476, 0.6, 1.583),
    (2.973, 0.31, None),
    (13.849, 1.75, 1.5318),  # 5
    (-1.34, 0.1, None),
    (2.491, 0.75, 1.583),
    (1.012, 1.0, None),
    (INF, 0.5, 1.51633),
    (INF, 0.616311, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215492B2/example-1")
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
