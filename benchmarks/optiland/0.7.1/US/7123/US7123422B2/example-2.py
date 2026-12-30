"""Zoom lens, 13 elements, 56.91 to 194 mm, f/3.73 to 5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d24
    1: (1.47621, 20.99175, 38.50002),
    2: (33.3356, 0.71119, 60.00421),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -9.4702e-12, 2.9961e-14, -3.002e-15, 1.1891e-17),
}  # fmt: skip


def rows(d5, d10, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (53.74734, 1.4, 1.75692),  # 1
        (32.60723, 7.51878, 1.5168),
        (-151.34076, 0.1, None),
        (84.5, 2.0, 1.5168),
        (88.0, d5, None),  # 5
        (-88.81223, 2.87459, 1.84666),
        (-25.54935, 1.2, 1.6968),
        (60.2004, 2.22689, None),
        (-33.85493, 1.2, 1.748099),
        (3205.27995, d10, None),  # 10
        (49.62686, 4.30672, 1.518601),
        (-74.99845, 0.8, None),
        (INF, 1.0, None),
        (65.01156, 5.82118, 1.603001),
        (-23.76273, 1.2, 1.80384),  # 15
        (149.99989, 0.0, 10001.0),
        (150.00016, 0.1, None),
        (20.58525, 4.55222, 1.603001),
        (81.42333, 12.09084, None),
        (27.75124, 0.90446, 1.804109),  # 20
        (11.81096, 5.58386, 1.60342),
        (-37.34213, 2.32884, None),
        (-15.85966, 1.22709, 1.748099),
        (235.22793, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123422B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
