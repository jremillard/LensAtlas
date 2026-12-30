"""Zoom lens, 7 elements, 28.98 to 77.2 mm, f/5.79 to 9.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (14.255, 5.924679),
    2: (6.334, 28.272751),
    3: (2.65, 55.975089),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.7905e-05, -3.3674e-07, -4.0634e-09),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-17.063, 1.58, 1.834),  # 1
        (-360.0147, 0.23, None),
        (40.7019, 6.07, 1.51633),
        (-58.4898, 0.95, None),
        (-101.5871, 2.3, 1.52542),  # 5
        (-49.3362, 0.5, None),
        (26.0142, 4.1, 1.48749),
        (-16.7985, 1.0, None),
        (INF, d9, None),
        (-66.6079, 3.0, 1.51633),  # 10
        (-21.192, 0.3, None),
        (-35.8397, 1.4, 1.53172),
        (-97.3173, 4.15, None),
        (-13.5576, 1.72, 1.713),
        (-465.998, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6597514B2/embodiment-3")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
