"""Headset eyepiece, 4 elements, 14.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.73  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.38181e-07, 7.61577e-10, 1.97719e-12, -1.54347e-14, 2.91621e-17),
    10: (0.0, -1.38181e-07, 7.61577e-10, 1.97719e-12, -1.54347e-14, 2.91621e-17),
    14: (0.0, -0.000107263, 2.05131e-07, 0.0, 0.0, 0.0),
    15: (0.0, -0.000104715, 2.21415e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (INF, 0.2, 1.49),
    (INF, 0.1, 1.51),
    (INF, 0.2, 1.58),
    (INF, 6.5, 1.54),  # 5
    (-47.217, -6.5, "mirror"),
    (INF, -0.2, 1.58),
    (INF, 0.2, "mirror"),
    (INF, 6.5, 1.54),
    (-47.217, 3.0, 1.607),  # 10
    (INF, 0.2, 1.58),
    (INF, 0.2, 1.49),
    (INF, 0.5, None),
    (33.118, 3.14, 1.53),
    (63.161, 1.33, None),  # 15
    (43.2, 0.7, 1.51633),
    (42.5, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12809142B2/example-4")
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
