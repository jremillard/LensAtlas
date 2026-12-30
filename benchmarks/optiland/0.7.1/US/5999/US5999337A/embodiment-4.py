"""Camera lens, 7 elements, 5.46 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00052474, -1.2386e-06, 2.4732e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.515, 1.2, 1.6691),  # 1
    (4.483, 1.63, None),
    (6.123, 1.1, 1.69895),
    (3.752, 2.16, None),
    (11.41, 2.0, 1.84666),  # 5
    (177.69, 2.07, None),
    (INF, 3.22, None),
    (-18.483, 2.25, 1.816),
    (-6.8, 0.1, None),
    (24.213, 3.19, 1.60311),  # 10
    (-5.249, 1.2, 1.84666),
    (-30.259, 0.1, None),
    (11.37, 1.9, 1.804),
    (28.36, 3.87, None),
    (INF, 5.0, 1.51633),  # 15
    (INF, 0.002671, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999337A/embodiment-4")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[13:-1])
print(json.dumps(out))
