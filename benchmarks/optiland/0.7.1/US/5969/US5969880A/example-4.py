"""Zoom lens, 9 elements, 39.01 to 135 mm, f/4.7 to 12. Optiland 0.7.1.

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

POSITIONS = {  # d4, d13, d17
    1: (2.5, 14.21, 9.86),
    2: (9.59, 7.51, 29.71),
    3: (17.45, 2.3, 66.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, 5.2537e-05, -1.8561e-08, 0.0),
    14: (0.0, 8.0546e-05, -1.5656e-07, 5.9799e-09),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-34.104, 1.5, 1.84666),  # 1
        (-48.983, 0.1, None),
        (33.6, 3.35, 1.48749),
        (-68.0, d4, None),
        (-19.92, 1.5, 1.883),  # 5
        (19.92, 2.91, 1.76182),
        (-287.519, 0.64, None),
        (33.0, 2.0, 1.51823),
        (392.42, 1.59, None),
        (23.537, 1.5, 1.84666),  # 10
        (16.0, 3.57, 1.58636),
        (-19.904, 1.3, None),
        (INF, d13, None),
        (-123.609, 2.6, 1.58547),
        (-32.594, 3.6, None),  # 15
        (-10.663, 1.5, 1.72916),
        (-174.303, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5969880A/example-4")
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
