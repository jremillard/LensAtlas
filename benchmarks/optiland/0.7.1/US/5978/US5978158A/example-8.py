"""Wide-angle lens with a diffractive surface, 3 elements, 5.1587 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00035131, -7.5155e-06, 5.3923e-07, -1.7821e-08),
    7: (0.0, 0.0015188, -4.5506e-06, 3.738e-07, 2.0762e-09),
    8: (0.0, 3.2781e-07, -2.621e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.6201, 2.2412, 1.49241),  # 1
    (261.4476, 0.15, None),
    (19.059, 0.7, 1.49241),
    (2.6155, 3.7498, None),
    (INF, 2.9187, None),  # 5
    (18.914, 3.3951, 1.6779),
    (-5.2254, 1.4776, None),
    (78000.0, 0.0, 1001.0),
    (INF, 1.5, 1.49241),
    (INF, 1.15, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),
    (INF, 0.9899, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-8")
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
