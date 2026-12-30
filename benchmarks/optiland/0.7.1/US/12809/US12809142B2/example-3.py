"""Headset eyepiece, 3 elements, 18.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.69732e-07, -4.58512e-10, 1.04438e-12, -1.18179e-15, 5.77673e-19),
    10: (0.0, 1.69732e-07, -4.58512e-10, 1.04438e-12, -1.18179e-15, 5.77673e-19),
    11: (0.0, 2.90606e-05, -6.94977e-08, 9.77055e-11, -7.27403e-14, 1.95997e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 15.0, None),  # 1
    (INF, 0.2, 1.49),
    (INF, 0.1, 1.51),
    (INF, 0.2, 1.58),
    (INF, 9.6, 1.544),  # 5
    (-61.371, -9.6, "mirror"),
    (INF, -0.2, 1.58),
    (INF, 0.2, "mirror"),
    (INF, 9.6, 1.544),
    (-61.371, 3.0, 1.66),  # 10
    (-63.802, 4.46, None),
    (54.4, 0.2, 1.58),
    (54.2, 0.2, 1.49),
    (54.0, 0.7, 1.51633),
    (53.3, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12809142B2/example-3")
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
