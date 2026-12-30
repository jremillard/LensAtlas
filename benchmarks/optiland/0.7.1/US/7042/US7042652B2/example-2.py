"""Zoom lens, 8 elements, 6.3 to 17.96 mm, f/2.82 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (16.795, 5.246, 1.145158),
    2: (7.486, 10.952, 1.145066),
    3: (1.969, 20.59, 1.144477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00022141403, -9.8315512e-07, -1.2665146e-07, 2.1892832e-09),
    2: (0.0, -0.00041319057, 3.5767279e-06, -1.0285107e-06, 0.0),
    6: (0.0, -0.00048507047, -3.6847986e-06, -3.8677473e-07, 5.3001741e-09),
    12: (0.0, -0.0012302973, -3.4096106e-05, -2.3506071e-06, 0.0),
    13: (0.0, -0.0009039241, -2.9013757e-05, -8.8562562e-07, 0.0),
    14: (0.0, -0.00020228644, 2.1015759e-06, -4.8545406e-08, 0.0),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (-31.648, 1.8, 1.53048),  # 1
        (5.645, 3.2, None),
        (10.861, 2.4, 1.62017),
        (25.37, d4, None),
        (INF, 0.4, None),  # 5
        (7.9, 3.056, 1.53048),
        (-19.046, 1.0, None),
        (127.253, 1.808, 1.835),
        (-5.668, 0.01, 1.514),
        (-5.668, 1.5, 1.6727),  # 10
        (6.5, 1.5, None),
        (12.359, 1.8, 1.53048),
        (44.765, d13, None),
        (19.099, 2.381, 1.53048),
        (-22.808, 1.96, None),  # 15
        (INF, 0.5, 1.54426),
        (INF, 1.0, None),
        (INF, 0.5, 1.5168),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7042652B2/example-2")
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
