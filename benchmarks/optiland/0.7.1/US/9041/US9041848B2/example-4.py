"""Projection zoom lens, 20 elements, -6.89 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 31  # not given in the patent
EPD = 0.34  # no value depends on it

POSITIONS = {  # d30, d32, d42
    1: (3.66, 7.82, 3.218564),
    2: (9.39, 2.1, 3.225924),
    3: (0.85, 10.64, 3.21485),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.893e-05, -2.472e-07, 5.381e-10, -3.802e-13, -4.379e-16, 7.3562e-19),
    2: (0.0, 1.807e-06, 3.83e-07, -5.955e-09, 3.466e-12, 1.604e-13, -5.7934e-16),
    38: (0.0, -1.89e-05, -1.774e-08, 2.406e-11, -2.501e-14, 7.008e-17, 0.0),
    39: (0.0, 7.924e-06, -2.017e-08, 7.022e-11, -1.408e-13, 3.292e-16, 0.0),
}  # fmt: skip


def rows(d30, d32, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (83.035, 3.33, 1.768),  # 1
        (13.997, 4.9, None),
        (18.992, 3.23, 1.799),
        (8.723, 5.55, None),
        (-237.318, 1.01, 1.784),  # 5
        (14.347, 1.41, None),
        (41.907, 1.7, 1.772),
        (-726.137, 0.5, None),
        (28.677, 12.6, 1.772),
        (-15.734, 1.56, None),  # 10
        (79.794, 1.61, 1.696),
        (-10.728, 1.0, 1.805),
        (10.306, 1.94, 1.563),
        (-34.894, 11.0, None),
        (-184.875, 2.53, 1.799),  # 15
        (-28.022, 0.2, None),
        (20.765, 4.02, 1.805),
        (390.472, 7.06, None),
        (INF, 9.19, None),
        (-12.985, 1.5, 1.805),  # 20
        (-99.493, 5.1, None),
        (-17.029, 5.07, 1.805),
        (-15.357, 0.5, None),
        (457.856, 6.09, 1.772),
        (-35.37, 1.52, None),  # 25
        (944.629, 2.95, 1.805),
        (-75.396, 0.5, None),
        (62.959, 3.27, 1.805),
        (1070.925, 23.01, None),
        (INF, d30, None),  # 30
        (-87.951, 1.0, 1.487),
        (-162.164, d32, None),
        (-12.686, 2.36, 1.799),
        (39.274, 5.46, 1.772),
        (-31.754, 0.5, None),  # 35
        (67.885, 7.51, 1.496),
        (-32.069, 0.5, None),
        (-625.0, 7.32, 1.677),
        (-22.773, 2.0, None),
        (INF, 30.0, 1.516),  # 40
        (INF, 19.0, 1.805),
        (INF, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9041848B2/example-4")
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
print(json.dumps(out))
