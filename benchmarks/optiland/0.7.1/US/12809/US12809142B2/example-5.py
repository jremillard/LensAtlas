"""Headset eyepiece, 6 elements, 13.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.69  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 7.86898e-08, -9.99204e-09, 6.36425e-11, -2.20795e-13, 2.88649e-16),
    10: (0.0, 7.86898e-08, -9.99204e-09, 6.36425e-11, -2.20795e-13, 2.88649e-16),
    11: (0.0, -0.000114287, 5.91339e-07, -2.28815e-09, 5.16921e-12, -5.1121e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (-37.898, 0.2, 1.49),
    (-37.698, 0.1, 1.51),
    (-37.598, 0.2, 1.58),
    (-37.398, 6.5, 1.54),  # 5
    (-24.733, -6.5, "mirror"),
    (-37.398, -0.2, 1.58),
    (-37.598, 0.2, "mirror"),
    (-37.398, 6.5, 1.54),
    (-24.733, 2.0, 1.64),  # 10
    (-1305.271, 0.5, None),
    (INF, 0.2, 1.58),
    (INF, 0.2, 1.49),
    (INF, 0.76, None),
    (44.66, 0.7, 1.51633),  # 15
    (43.96, 0.0, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12809142B2/example-5")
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
