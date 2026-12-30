"""Wide-angle camera lens without ghost images, f/2.8, example 8. Optiland 0.7.1.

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
    3: (0.0, -0.028447, 0.027459, -0.020662, 0.0056636),
    4: (0.0, -0.082438, -0.084727, 0.07059, -0.12894),
    11: (0.0, -0.038285, -0.0026958, 0.0, 0.0),
    12: (0.0, 0.0066234, -0.0009178, 0.00042182, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.62, 0.43, 1.73),  # 1
    (1.37, 0.9, None),
    (8.05, 0.27, 1.53),
    (1.04, 0.5, None),
    (3.36, 1.65, 1.92),  # 5
    (INF, 0.06, None),
    (INF, 0.36, None),
    (5.69, 1.21, 1.73),
    (-1.22, 0.18, 1.92),
    (-2.63, 0.04, None),  # 10
    (INF, 0.7, 1.53),
    (-1.93, 0.55, None),
    (INF, 0.18, 1.52),
    (INF, 1.37, None),
    (INF, 0.18, 1.52),  # 15
    (INF, 0.19, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8873167B2/example-8")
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
