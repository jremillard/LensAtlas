"""Zoom lens, 18 elements, 16.4 to 48.5 mm, f/2.9. Optiland 0.7.1.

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
    1: (1.0, 6.696, 23.511, 1.5, 9.848, 37.498001),
    2: (2.967, 8.038, 6.739, 7.349, 4.039, 52.385678),
    3: (32.172, 8.363, 1.5, 9.848, 1.5, 62.836687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.09778e-05, -1.68183e-08, 1.45658e-11, -1.22128e-14),
    11: (44.65936, 1.20183e-06, 1.13729e-08, -2.02364e-10, 7.90405e-13),
    18: (0.0, -8.72559e-06, -8.20277e-09, -1.07667e-12, -3.25462e-14),
    29: (0.0, -3.33429e-06, 1.13062e-08, -4.50608e-11, 1.15988e-13),
}  # fmt: skip


def rows(d5, d11, d14, d20, d25, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (2692.178, 2.37, 1.84666),  # 1
        (151.356, 5.1, 1.804),
        (3686.73, 0.15, None),
        (71.758, 6.39, 1.755),
        (233.756, d5, None),  # 5
        (78.496, 0.05, 1.5297),
        (57.064, 1.5, 1.83481),
        (15.892, 9.04, None),
        (-91.408, 1.4, 1.6968),
        (27.396, 6.42, 1.68948),  # 10
        (-103.276, d11, None),
        (-27.881, 1.0, 1.53775),
        (80.466, 2.98, 1.90366),
        (-1034.624, d14, None),
        (34.665, 6.01, 1.55332),  # 15
        (-68.601, 1.0, None),
        (INF, 2.3, None),
        (52.301, 6.32, 1.61881),
        (-32.784, 3.48, 1.84666),
        (-73.735, d20, None),  # 20
        (-437.375, 1.4, 2.001),
        (69.701, 1.67, None),
        (-103.385, 1.4, 1.8061),
        (27.165, 3.97, 1.94595),
        (166.724, d25, None),  # 25
        (104.775, 1.4, 1.84666),
        (26.064, 6.25, 1.497),
        (-52.988, 0.15, None),
        (46.59, 6.2, 1.4971),
        (-51.757, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11307393B2/table-16")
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
