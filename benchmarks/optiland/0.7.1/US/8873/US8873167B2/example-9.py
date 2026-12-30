"""Wide-angle camera lens without ghost images, f/2.3, example 9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.01339, -0.001621, 8.889e-05, -1.978e-06),
    4: (0.0, 0.01561, 0.004859, -0.001403, 0.0),
    11: (-48.118, 0.0, -0.0004941, 0.0, 0.0),
    12: (0.0, -0.001826, 0.001318, -0.000137, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.28, 1.0, 1.72),  # 1
    (3.52, 2.54, None),
    (-9.89, 1.0, 1.53),
    (2.2, 2.89, None),
    (6.44, 1.75, 1.7),  # 5
    (-5.37, 0.1, None),
    (INF, 1.38, None),
    (7.05, 2.25, 1.73),
    (-2.44, 0.5, 1.92),
    (INF, 0.1, None),  # 10
    (7.4, 1.86, 1.53),
    (-4.54, 2.0, None),
    (INF, 0.4, 1.52),
    (INF, 0.125, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-9")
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
