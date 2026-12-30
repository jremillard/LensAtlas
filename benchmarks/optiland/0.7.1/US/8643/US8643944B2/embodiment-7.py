"""Infrared zoom lens, 5 elements, 14.04 to 39.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 10.6  # um
STOP = 7
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10, d12
    1: (14.025, 25.89, 16.229, 1.563, 17.995),
    2: (27.906, 12.009, 14.603, 3.189, 17.995),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-30.6441, 8.85008e-07, -2.369e-10),
    7: (-16.1838, 1.09487e-05, -2.76752e-07),
    8: (7.9385, -2.4108e-05, -2.09727e-07),
    10: (81.6428, 1.18066e-06, -1.06211e-08),
}  # fmt: skip


def rows(d2, d6, d8, d10, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (161.1561, d2, None),
        (-110.0, 1.0, 4.0032),
        (81.7103, 1.315, None),
        (-59.6537, 1.0, 4.0032),  # 5
        (-97.6426, d6, None),
        (40.7897, 3.0, 4.0032),
        (63.2175, d8, None),
        (49.0, 3.0, 4.0032),
        (141.9859, d10, None),  # 10
        (INF, 1.0, 4.0032),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8643944B2/embodiment-7")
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
out["bf"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
