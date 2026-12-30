"""Fisheye lens, 12 elements, 8.6 mm, f/4.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -1.76963e-05, 3.26383e-08, -1.05539e-09, 4.81924e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.0, 2.6, 1.883),  # 1
    (18.8, 14.93, None),
    (35.322, 1.8, 1.804),
    (16.287, 5.48, None),
    (-46.223, 1.76, 1.497),  # 5
    (13.376, 7.0, 1.8061),
    (-47.309, 2.2, None),
    (-20.1, 3.89, 1.883),
    (40.029, 7.5, None),
    (18.752, 2.0, 1.6727),  # 10
    (-59.051, 2.14, None),
    (INF, 2.09, None),
    (-26.832, 1.3, 1.883),
    (11.24, 2.99, 1.5927),
    (-29.783, 0.81, None),  # 15
    (27.363, 4.6, 1.497),
    (-11.048, 1.5, 1.8061),
    (-167.229, 0.26, None),
    (83.923, 5.22, 1.456),
    (-14.175, 0.34, None),  # 20
    (117.39, 2.6, 1.58313),
    (-48.28, 39.988692, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223439B2/example-3")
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
