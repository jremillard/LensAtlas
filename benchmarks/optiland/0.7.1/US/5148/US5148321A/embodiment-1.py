"""Zoom lens, 8 elements, 36 to 69 mm, f/4.34 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d16
    1: (3.793, 8.841, 9.799663),
    2: (7.662, 4.972, 19.92172),
    3: (10.725, 1.908, 33.35406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 0.00016073, -2.4044e-06, 2.6479e-07, -8.8591e-09),
    14: (0.0, -8.5285e-05, -8.3127e-08, -1.3005e-09, 0.0),
}  # fmt: skip


def rows(d3, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (12.1622, 1.0, 1.72825),  # 1
        (9.5842, 3.2327, 1.51633),
        (21.3646, d3, None),
        (INF, 1.6092, None),
        (-9.9972, 0.8, 1.834),  # 5
        (-24.0435, 0.1, None),
        (10.8709, 1.0, 1.78472),
        (10.2303, 0.6024, None),
        (28.669, 2.379, 1.56384),
        (-11.1168, 0.15, None),  # 10
        (-22.1167, 1.1949, 1.78472),
        (-17.0012, d12, None),
        (-22.7663, 2.5, 1.49216),
        (-26.848, 1.5974, None),
        (-13.1638, 1.7, 1.51633),  # 15
        (149.9658, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5148321A/embodiment-1")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
