"""Wide-angle camera lens without ghost images, f/2.3, example 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0209, -0.00275, 0.000266, -1.387e-05, 3.11e-07),
    4: (0.0, 0.00885, -0.0012, -0.000293, 0.0, 0.0),
    11: (-12.906, 0.0, 0.001715, 0.0, 0.0, 0.0),
    12: (0.0, 0.01185, 0.0004205, 0.0008997, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.91, 1.0, 1.77),  # 1
    (3.496, 3.05, None),
    (-4.086, 0.8, 1.53),
    (2.51, 1.024, None),
    (5.457, 1.75, 1.847),  # 5
    (-16.95, 1.811, None),
    (INF, 0.206, None),
    (2.872, 2.25, 1.517),
    (-2.5, 0.5, 1.847),
    (INF, 0.1, None),  # 10
    (4.041, 1.607, 1.53),
    (-2.684, 2.376, None),
    (INF, 0.4, 1.52),
    (INF, 0.125, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-10")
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
