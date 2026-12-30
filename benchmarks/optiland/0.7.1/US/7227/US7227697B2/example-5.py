"""Zoom lens, 4 elements, 3.6 to 10.8 mm, f/2.8 to 4.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.18  # no value depends on it

POSITIONS = {  # d2, d5, d7, d11
    1: (4.78, 0.32, 0.63, 0.525945),
    2: (2.35, 0.38, 3.0, 0.453381),
    3: (0.21, 0.78, 4.73, 0.436591),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000463841, 0.00108537, -6.9834e-05),
    2: (0.0, -0.00188067, 0.00155321, 0.000117595),
    4: (-0.937, 0.00197158, -0.00162289, 0.0),
    5: (0.0, 0.0338035, -0.0114048, 0.00203601),
    7: (-0.819, -0.00316022, 0.0255549, -0.0044906),
    9: (-15.541, -0.00665987, 0.000178885, -4.33306e-06),
}  # fmt: skip


def rows(d2, d5, d7, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-6.732, 0.5, 1.52542),  # 1
        (6.165, d2, None),
        (INF, -0.01, None),
        (2.048, 1.35, 1.52542),
        (-3.022, d5, None),  # 5
        (183.412, 0.5, 1.60687),
        (1.933, d7, None),
        (-17.147, 0.78, 1.8061),
        (-6.33, 2.73, None),
        (INF, 0.5, 1.51633),  # 10
        (INF, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7227697B2/example-5")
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
