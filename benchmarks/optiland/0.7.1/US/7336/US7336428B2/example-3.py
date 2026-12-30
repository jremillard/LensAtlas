"""Zoom lens, 8 elements, 3.995 to 17.995 mm, f/2.77 to 4.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (27.65, 3.8, 4.77),
    2: (10.79, 13.22, 3.08),
    3: (2.05, 27.89, 1.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.09346e-22, 7.42289e-06, -8.34361e-08, 2.82193e-10),
    4: (-0.145, -0.000276977, 8.02851e-06, -1.22644e-07, -8.03256e-13),
    8: (-4.326, 3.58731e-06, 1.37882e-06, -1.1829e-07, 3.5721e-09),
    15: (27.818, -0.0005163, -6.6341e-07, -1.73194e-06, -5.52968e-10),
    16: (0.0, -0.000287839, 4.8582e-05, -5.3416e-06, 1.27186e-07),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (4500.383, 1.32, 1.7725),  # 1
        (9.359, 2.41, None),
        (24.524, 1.39, 1.7433),
        (8.963, 2.41, None),
        (17.943, 2.89, 1.84666),  # 5
        (284.297, d6, None),
        (INF, 0.5, None),
        (19.436, 1.53, 1.7433),
        (137.997, 0.18, None),
        (11.381, 3.19, 1.7725),  # 10
        (4390.531, 3.25, 1.84666),
        (8.26, 0.69, None),
        (26.872, 2.09, 1.48749),
        (-12.935, d14, None),
        (24.5, 1.9, 1.497),  # 15
        (-24.796, d16, None),
        (INF, 0.76, 1.54771),
        (INF, 0.44, None),
        (INF, 0.4, 1.51633),
        (INF, 0.6, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7336428B2/example-3")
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
