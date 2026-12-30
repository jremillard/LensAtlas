"""Camera lens, 11 elements, 24.6 mm, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.4358  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 2.60951e-05, 1.64693e-08, -1.72517e-10, 3.58053e-13, -4.95966e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (98.467, 2.8, 1.83481),  # 1
    (36.54, 6.05, None),
    (73.179, 2.3, 1.741),
    (38.849, 7.74, None),
    (1019.549, 5.62, 1.6779),  # 5
    (-71.829, 3.59, None),
    (45.089, 5.15, 1.84666),
    (-484.645, 1.7, 1.497),
    (20.567, 7.0, None),
    (INF, 5.13, None),  # 10
    (27.168, 6.21, 1.755),
    (-58.056, 0.15, None),
    (-7849.793, 1.61, 1.84666),
    (36.282, 5.1, None),
    (INF, 5.26, None),  # 15
    (-15.475, 1.5, 1.84666),
    (84.296, 3.77, 1.755),
    (-47.177, 0.15, None),
    (-463.672, 7.53, 1.6516),
    (-20.922, 0.15, None),  # 20
    (-145.877, 3.85, 1.745),
    (-32.355, 37.955509, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8203793B2/example-5")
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
