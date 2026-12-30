"""Zoom lens, 11 elements, 4.161 to 55.932 mm, f/1.47 to 1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.5, 23.908, 7.9542, 2.0108, 0.4024561),
    2: (17.811, 6.597, 4.0352, 5.9298, 0.4004306),
    3: (21.56, 2.848, 6.2289, 3.7361, 0.3945828),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.76026e-05, 5.47769e-07, -1.83782e-07, 1.99482e-09),
    11: (0.0, -0.000221404, -1.72418e-06, 2.75784e-08, -6.79334e-10),
    12: (0.0, 0.000171017, -2.36394e-06, 8.95789e-08, -1.35203e-09),
    15: (0.0, -0.000118887, -1.91761e-06, 5.59757e-08, -1.29318e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (56.317, 1.38, 1.84666),  # 1
        (27.817, 8.28, 1.62041),
        (-301.3, 0.23, None),
        (24.864, 4.95, 1.6968),
        (73.699, d5, None),  # 5
        (75.634, 0.92, 1.7725),
        (6.711, 3.85, None),
        (-10.55, 0.92, 1.66547),
        (8.133, 2.88, 1.80518),
        (INF, d10, None),  # 10
        (8.685, 4.26, 1.66547),
        (-19.013, 1.15, None),
        (27.094, 0.92, 1.84666),
        (8.272, d14, None),
        (11.192, 4.37, 1.60602),  # 15
        (-7.92, 0.92, 1.80518),
        (-15.79, d17, None),
        (INF, 4.0, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5940221A/example-2")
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
