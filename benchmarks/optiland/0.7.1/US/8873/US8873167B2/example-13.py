"""Wide-angle camera lens without ghost images, f/2.2, example 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.00303, -0.000179, 3.111e-06),
    4: (0.0, 0.00112, -0.000383, 0.0),
    8: (0.0, -0.000998, 0.000619, 0.0),
    10: (0.0, 0.00801, 0.00214, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.484, 1.0, 1.73),  # 1
    (4.276, 3.5, None),
    (-10.009, 1.0, 1.534),
    (4.029, 1.618, None),
    (INF, 2.5, 1.847),  # 5
    (-7.86, 5.087, None),
    (INF, 1.093, None),
    (3.06, 2.21, 1.535),
    (-2.3, 1.816, 1.633),
    (-4.342, 2.8, None),  # 10
    (INF, 0.4, 1.516),
    (INF, 0.127, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-13")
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
