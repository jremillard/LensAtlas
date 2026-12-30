"""Photographic lens, 5 elements, 24.3 mm, f/3.62. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.112, 0.00059605, 1.9307e-05, -2.2686e-07, 1.6149e-08, -3.7848e-13),
    9: (1.1325, -1.3427e-06, -4.297e-06, 5.2512e-08, -1.7889e-09, 1.3792e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-38.318, 1.2, 1.75),  # 1
    (30.09, 1.0, None),
    (8.045, 3.0, 1.801),
    (135.821, 1.0, None),
    (125.864, 1.0, 1.5834),  # 5
    (17.063, 1.0, None),
    (INF, 2.6, None),
    (77.417, 2.5, 1.5834),
    (-11.179, 4.2, None),
    (-7.309, 1.8, 1.75),  # 10
    (-26.526, 8.991, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5398136A/embodiment-3")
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
