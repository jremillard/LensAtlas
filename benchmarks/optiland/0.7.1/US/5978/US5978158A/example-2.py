"""Wide-angle lens with a diffractive surface, 2 elements, 5.0404 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0014442, -0.0026631, 0.00088923, -0.00020382),
    5: (0.0, 0.0027192, 9.7868e-05, -6.2799e-06, 6.2732e-07),
    6: (0.0, 3.9604e-07, -2.7532e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.1271, 0.8, 1.49241),  # 1
    (2.1845, 3.648, None),
    (INF, 2.4758, None),
    (10.7443, 3.5202, 1.49241),
    (-4.0459, 2.1375, None),  # 5
    (79590.0, 0.0, 1001.0),
    (INF, 1.5, 1.49241),
    (INF, 1.0, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),  # 10
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 1.2095, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-2")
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
