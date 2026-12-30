"""Photographic lens, 8 elements, 3.8 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.9541e-05, -2.59e-09, -2.353e-09, 2.0854e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.181, 2.26, 1.7725),  # 1
    (8.264, 4.27, None),
    (44.052, 1.5, 1.83481),
    (9.92, 2.8, None),
    (-30.455, 1.1, 1.82333),  # 5
    (9.216, 6.34, 1.84666),
    (-18.87, 12.81, None),
    (285.71, 6.86, 1.71162),
    (-24.205, 0.1, None),
    (85.555, 1.5, 1.84666),  # 10
    (9.889, 8.48, 1.65983),
    (-61.772, 1.58, None),
    (17.22, 9.39, 1.7432),
    (-24.924, 5.0, None),
    (INF, 6.0, 1.49782),  # 15
    (INF, -0.0002110753, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477389A/embodiment-1")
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
