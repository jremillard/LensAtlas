"""Wide-angle camera lens without ghost images, f/2.8, example 7. Optiland 0.7.1.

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
    3: (0.0, 0.043957, -0.020286, 0.00035175, 0.0012608),
    4: (0.0, -0.021935, -0.022624, -0.10886, 0.0),
    11: (0.0, -0.032137, -0.0052389, 0.0, 0.0),
    12: (0.0, 0.013074, -0.0018832, 0.00035945, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.94, 0.271, 1.73),  # 1
    (1.43, 1.001, None),
    (18.4, 0.457, 1.53),
    (1.09, 0.39, None),
    (2.41, 1.645, 1.85),  # 5
    (-177.02, 0.056, None),
    (INF, 0.416, None),
    (5.24, 1.256, 1.73),
    (-1.22, 0.184, 1.92),
    (-2.78, 0.037, None),  # 10
    (-36.8, 0.685, 1.53),
    (-1.91, 0.552, None),
    (INF, 0.184, 1.52),
    (INF, 1.32, None),
    (INF, 0.184, 1.52),  # 15
    (INF, 0.195, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-7")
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
