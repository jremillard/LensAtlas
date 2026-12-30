"""Super wide angle camera lens, 7 elements, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.020485, -0.0025925, 0.00024634, -1.1119e-05),
    4: (0.0, 0.050708, -0.0052255, 0.0034087, -0.00073846),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.66, 0.364, 1.7725),  # 1
    (3.274, 1.637, None),
    (-8.06, 2.485, 1.49176),
    (3.032, 3.046, None),
    (-11.339, 0.655, 1.84666),  # 5
    (-3.881, 0.546, None),
    (INF, 2.417, None),
    (28.148, 0.327, 1.84666),
    (3.022, 1.455, 1.51633),
    (-4.79, 0.036, None),  # 10
    (4.0, 0.327, 1.84666),
    (2.425, 1.637, 1.7725),
    (-11.318, 0.0, None),
    (INF, 0.437, 1.51633),
    (INF, 2.501, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5861999A/embodiment-3")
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
