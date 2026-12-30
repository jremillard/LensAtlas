"""Headset eyepiece, 2 elements, 14.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.0793e-07, -1.20647e-09, 9.57432e-12, -2.62069e-14, 3.48383e-17),
    10: (0.0, 1.0793e-07, -1.20647e-09, 9.57432e-12, -2.62069e-14, 3.48383e-17),
    11: (0.0, 5.45637e-05, -6.07318e-07, 2.7478e-09, -6.6515e-12, 6.85403e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (INF, 0.2, 1.49),
    (INF, 0.1, 1.51),
    (INF, 0.2, 1.58),
    (INF, 7.0, 1.545),  # 5
    (-44.529, -7.0, "mirror"),
    (INF, -0.2, 1.58),
    (INF, 0.2, "mirror"),
    (INF, 7.0, 1.545),
    (-44.529, 3.5, 1.64),  # 10
    (-332.092, 1.08, None),
    (INF, 0.2, 1.58),
    (INF, 0.2, 1.49),
    (INF, 1.2, None),
    (INF, 0.7, 1.51633),  # 15
    (INF, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12809142B2/example-1")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
