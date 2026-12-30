"""Wide-angle lens with a diffractive surface, 2 elements, 5.0984 mm, f/2.8. Optiland 0.7.1.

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
    1: (0.0, 0.0011852, -2.0846e-05, 4.6474e-06, -9.289e-08),
    5: (0.0, 0.0019697, 1.4761e-06, 3.3153e-07, 6.0026e-08),
    8: (-1.0, -3.2821e-07, 2.806e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.7397, 1.0961, 1.53996),  # 1
    (2.6947, 4.4445, None),
    (INF, 2.8391, None),
    (11.151, 4.0008, 1.53996),
    (-4.9152, 1.4514, None),  # 5
    (INF, 2.0, 1.45851),
    (INF, 0.0, 1001.0),
    (-77800.0, 1.4877, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),  # 10
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 1.2098, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-1")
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
