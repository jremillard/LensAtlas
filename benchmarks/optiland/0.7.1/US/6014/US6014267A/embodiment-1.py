"""Zoom lens, 11 elements, 50 to 34 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d23
    1: (2.0, 19.217, -8.5e-05),
    2: (16.249, 10.859, -0.000446),
    3: (37.203, 2.5, 5.5e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0, 3.0729e-06, 1.531e-09, 2.6608e-12, 7.0583e-15),
    19: (0.0, 1.5894e-06, 4.8852e-10, -3.9042e-13, 8.425e-16),
}  # fmt: skip


def rows(d6, d11, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (318.607, 3.3, 1.497),  # 1
        (23.806, 7.3, None),
        (46.016, 4.8, 1.493),
        (52.509, 23.6, None),
        (-25.607, 7.3, 1.62041),  # 5
        (-27.257, d6, None),
        (-364.469, 3.0, 1.80518),
        (79.25, 8.8, 1.67),
        (-79.25, 0.25, None),
        (65.499, 6.2, 1.67),  # 10
        (-818.003, d11, None),
        (INF, 1.8, None),
        (-157.604, 2.7, 1.7545),
        (61.878, 5.5, 1.80518),
        (574.386, 50.0, None),  # 15
        (333.262, 3.0, 1.84666),
        (50.75, 4.5, None),
        (103.719, 7.5, 1.493),
        (-155.682, 0.3, None),
        (66.646, 12.0, 1.497),  # 20
        (-55.102, 27.929, None),
        (INF, 35.5, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6014267A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
