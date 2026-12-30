"""Projection system with a curved mirror, 10 lenses, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.14  # no value depends on it

POSITIONS = {  # d15, d17, d19, d22
    1: (19.736, 2.232, 28.0, -376.756),
    2: (19.318, 2.225, 28.33, -305.269),
    3: (20.171, 2.239, 27.659, -504.219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    16: (0.0, -8.0074e-05, 4.0677e-07, -2.1234e-09, 5.5293e-13, 0.0, 0.0),
    17: (0.0, 0.00012524, 1.2998e-07, -3.1647e-09, 5.1021e-12, 0.0, 0.0),
    18: (-89.0, 0.00013771, -6.5372e-07, 1.8678e-09, -3.3643e-12, 0.0, 0.0),
    19: (-0.48675, -0.00013436, 2.7904e-07, -4.3024e-10, -6.5976e-13, 0.0, 0.0),
    22: (-0.83296, 3.225e-06, -2.44e-09, 1.9808e-12, -1.0792e-15, 3.2787e-19, -4.1519e-23),
}  # fmt: skip


def rows(d15, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (INF, 22.92, 1.51633),  # 1
        (INF, 1.0, None),
        (233.602, 4.633, 1.92286),
        (-31.948, 0.15, None),
        (15.973, 6.0, 1.62041),  # 5
        (-217.943, 1.0, 1.92286),
        (17.252, 4.0, 1.51633),
        (251.993, 0.103, None),
        (16.864, 5.0, 1.48749),
        (-21.447, 1.0, 2.001),  # 10
        (7.789, 3.5, 1.74077),
        (253.389, 2.095, None),
        (INF, 4.0, None),
        (-9.917, 2.0, 1.92286),
        (-9.449, d15, None),  # 15
        (16.998, 4.771, 1.53116),
        (-161.456, d17, None),
        (259.556, 1.8, 1.53116),
        (14.605, d19, None),
        (INF, 55.0, None),  # 20
        (INF, 45.0, None),
        (-34.621, d22, "mirror"),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10802389B2/example-2")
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
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
