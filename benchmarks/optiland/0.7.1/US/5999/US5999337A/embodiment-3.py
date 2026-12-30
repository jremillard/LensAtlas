"""Camera lens, 7 elements, 5.45 mm, f/2.8. Optiland 0.7.1.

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
    1: (0.0, 0.00048167, 3.4114e-06, 3.2663e-07),
    13: (-1.0, -0.00028, 4.6148e-06, -2.2529e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.663, 1.2, 1.6691),  # 1
    (4.483, 1.34, None),
    (12.268, 1.1, 1.69895),
    (3.752, 1.39, None),
    (11.306, 1.93, 1.84666),  # 5
    (-26.325, 1.56, None),
    (INF, 2.7, None),
    (-12.947, 2.36, 1.7725),
    (-5.83, 0.18, None),
    (18.093, 3.08, 1.60311),  # 10
    (-5.743, 1.2, 1.84666),
    (211.464, 0.26, None),
    (14.228, 2.11, 1.755),
    (-39.9, 3.59, None),
    (INF, 5.0, 1.51633),  # 15
    (INF, 0.001351, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5999337A/embodiment-3")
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
