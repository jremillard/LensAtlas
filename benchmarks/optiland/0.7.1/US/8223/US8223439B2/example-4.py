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
    21: (0.0, -1.67951e-05, 4.16847e-08, -1.60921e-09, 7.97209e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (62.0, 2.6, 1.883),  # 1
    (18.8, 15.34, None),
    (34.655, 1.8, 1.804),
    (16.78, 5.59, None),
    (-47.555, 1.71, 1.497),  # 5
    (13.587, 7.0, 1.8061),
    (-49.423, 2.42, None),
    (-20.234, 3.72, 1.883),
    (37.284, 7.19, None),
    (18.484, 2.0, 1.6727),  # 10
    (-60.38, 2.03, None),
    (INF, 2.31, None),
    (-26.891, 1.3, 1.883),
    (10.356, 2.97, 1.5927),
    (-29.143, 0.81, None),  # 15
    (27.12, 4.6, 1.497),
    (-11.055, 1.49, 1.8061),
    (-248.175, 0.22, None),
    (84.255, 4.97, 1.497),
    (-13.797, 0.33, None),  # 20
    (108.923, 2.6, 1.58313),
    (-57.478, 40.017134, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8223439B2/example-4")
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
