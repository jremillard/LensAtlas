"""Zoom lens, 12 elements, 4.14 to 32.04 mm, f/2.87 to 4.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d3, d11, d19, d21, d23, d25
    1: (1.502, 17.624, 1.0, 3.035, 2.398, 1.096462),
    2: (16.013, 5.282, 2.435, 3.219, 6.777, 1.104083),
    3: (31.946, 1.5, 2.129, 16.279, 3.715, 1.118543),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, -2.24018e-05, -2.12428e-06, 2.72297e-08, -1.84796e-10),
    13: (-1.0, 2.23437e-05, -5.44296e-06, 7.08038e-08, -5.5664e-09),
    14: (-1.0, -1.26217e-05, -4.78212e-06, -1.14776e-07, 4.28178e-10),
    21: (-1.0, 0.000147388, -1.15874e-05, 1.0686e-06, -5.19872e-08),
}  # fmt: skip


def rows(d3, d11, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (36.011, 1.0, 1.84666),  # 1
        (22.71, 6.05, 1.744),
        (150.806, d3, None),
        (37.052, 0.9, 1.883),
        (8.516, 3.34, None),  # 5
        (226.406, 1.32, 1.805),
        (7.407, 2.22, None),
        (13.788, 3.19, 1.84666),
        (-19.296, 0.69, None),
        (-13.131, 0.8, 1.883),  # 10
        (-192.699, d11, None),
        (INF, 0.5, None),
        (7.807, 2.77, 1.58289),
        (-66.067, 0.1, None),
        (8.534, 2.09, 1.497),  # 15
        (17.439, 1.0, 1.84666),
        (5.357, 0.67, None),
        (9.96, 2.0, 1.48749),
        (-60.622, d19, None),
        (-307.699, 1.5, 1.51503),  # 20
        (-53.481, d21, None),
        (10.632, 1.98, 1.48749),
        (23.583, d23, None),
        (INF, 1.22, 1.5168),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7342730B2/table-10")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
