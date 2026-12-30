"""Miniature camera lens, 2 elements, 4.97 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 2
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00240694, 1.29383e-06, -5.28133e-10, -1.12011e-12),
    2: (0.0, 0.00275436, -1.90534e-07, -6.80485e-10, -1.16406e-12),
    3: (0.0, 0.00176486, -3.45557e-07, -8.77817e-10, -1.46513e-12),
    4: (0.0, 0.00431567, -5.436e-07, -9.07253e-10, -1.49858e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.397, 5.0, 1.51825),  # 1
    (-4.264, 0.9, None),
    (5.773, 4.5, 1.80831),
    (12.314, 1.0, None),
    (INF, 0.8, 1.51825),  # 5
    (INF, 1.453509, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6011660A/example-1")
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
# From surface 4, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[3:-1])
print(json.dumps(out))
