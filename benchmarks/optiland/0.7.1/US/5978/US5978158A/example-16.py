"""Wide-angle lens with a diffractive surface, 2 elements, 5.0523 mm, f/2.8. Optiland 0.7.1.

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
    1: (0.0, 0.00081523, -1.3352e-05, 5.0095e-06, 5.6386e-12),
    4: (0.0, -0.0048364, -0.00021115, -4.6375e-05, 6.8037e-06),
    6: (0.0, 3.7138e-07, -4.4845e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.2075, 1.0142, 1.49241),  # 1
    (2.4698, 3.5541, None),
    (INF, 1.9017, None),
    (95.5457, 3.1192, 1.58423),
    (-3.8364, 0.0, 1001.0),  # 5
    (-3.836058, 3.016, None),
    (INF, 1.6, 1.51633),
    (INF, 2.02, 1.51633),
    (INF, 1.6, None),
    (INF, 0.75, 1.48749),  # 10
    (INF, 0.5838, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5978158A/example-16")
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
