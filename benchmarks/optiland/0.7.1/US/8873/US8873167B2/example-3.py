"""Wide-angle camera lens without ghost images, f/2.2, example 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0065903, -0.00056318, 1.4416e-05),
    4: (0.0, 0.0085372, 0.0013396, 0.0),
    11: (0.0, -0.013492, -0.00073674, 0.0),
    12: (0.0, 0.0033931, -6.3273e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.165, 0.8, 1.788),  # 1
    (3.5, 2.201, None),
    (188.543, 0.7, 1.535),
    (2.297, 2.191, None),
    (INF, 2.258, 1.847),  # 5
    (-4.925, 0.795, None),
    (INF, 0.653, None),
    (27.946, 1.953, 1.883),
    (-2.2, 0.4, 1.923),
    (INF, 0.106, None),  # 10
    (15.0, 1.591, 1.535),
    (-2.534, 3.172, None),
    (INF, 0.4, 1.516),
    (INF, 0.065, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-3")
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
