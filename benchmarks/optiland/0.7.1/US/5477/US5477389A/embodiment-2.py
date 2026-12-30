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

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -9.795e-05, 1.0894e-07, -1.1285e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.469, 2.05, 1.7725),  # 1
    (8.717, 4.54, None),
    (41.163, 1.88, 1.83481),
    (9.288, 2.78, None),
    (-42.341, 1.13, 1.67003),  # 5
    (6.943, 6.04, 1.71736),
    (-24.852, 17.12, None),
    (96.974, 4.73, 1.6691),
    (-19.675, 0.1, None),
    (186.361, 1.0, 1.84666),  # 10
    (12.663, 7.96, 1.7725),
    (-32.233, 0.1, None),
    (38.205, 8.37, 1.60311),
    (-23.598, 5.0, None),
    (INF, 6.0, 1.49782),  # 15
    (INF, -0.0003518915, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477389A/embodiment-2")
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
