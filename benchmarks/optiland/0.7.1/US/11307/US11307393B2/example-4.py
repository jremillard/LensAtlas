"""Zoom lens, 18 elements, 16.5 to 48.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20, d25, d30
    1: (1.0, 7.993, 23.724, 2.0, 12.349, 38.613024),
    2: (13.985, 8.005, 10.125, 7.97, 6.419, 46.2957),
    3: (31.376, 8.847, 2.0, 12.349, 2.0, 58.97837),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.20367e-05, -2.07979e-08, 1.96627e-11, -1.80585e-14),
    11: (28.84614, -6.92047e-08, 9.3942e-10, -1.20445e-10, 4.12078e-13),
    18: (0.0, -9.05652e-06, -1.05668e-08, 3.82396e-12, -4.30322e-14),
    29: (0.0, -3.22815e-06, 1.43652e-08, -6.60275e-11, 2.0102e-13),
}  # fmt: skip


def rows(d5, d11, d14, d20, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (2451.756, 2.26, 1.84666),  # 1
        (165.561, 4.46, 1.788),
        (2335.532, 0.15, None),
        (63.208, 6.26, 1.755),
        (181.795, d5, None),  # 5
        (114.364, 0.05, 1.5297),
        (73.287, 1.5, 1.83481),
        (16.0, 9.01, None),
        (-112.009, 1.4, 1.734),
        (44.41, 5.52, 1.68948),  # 10
        (-85.317, d11, None),
        (-27.853, 1.4, 1.603),
        (191.609, 3.02, 1.85478),
        (-128.098, d14, None),
        (34.776, 6.49, 1.55332),  # 15
        (-58.842, 1.0, None),
        (INF, 2.3, None),
        (56.494, 6.22, 1.61881),
        (-33.032, 1.4, 1.84666),
        (-79.415, d20, None),  # 20
        (-147.237, 1.4, 2.001),
        (107.016, 1.16, None),
        (-135.833, 1.4, 1.8061),
        (25.162, 3.71, 1.94595),
        (102.481, d25, None),  # 25
        (107.499, 1.4, 1.85478),
        (26.02, 5.78, 1.497),
        (-54.639, 0.15, None),
        (58.071, 5.89, 1.4971),
        (-40.822, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307393B2/example-4")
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
