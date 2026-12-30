"""Camera lens, 4 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.9e-05, 9.32e-08, -3.69e-10, 6.38e-13, -3.68e-16),
    2: (-4.932, 1.1e-05, -4.95e-08, 6.47e-11, 4e-16, 0.0),
    3: (-0.884, -0.000107, 3.52e-07, -6.71e-10, 3.73e-13, 0.0),
    4: (-1.77, 5.28e-06, 1.25e-07, -6.4e-10, 8.26e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.83, 15.42, 1.492),  # 1
    (-10.4, 4.5, None),
    (20.42, 2.43, 1.584),
    (4.62, 6.56, None),
    (20.99, 13.8, 1.487),  # 5
    (-30.17, 0.09, None),
    (17.96, 11.24, 1.755),
    (54.09, 4.31, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12235517B2/embodiment-1")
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
