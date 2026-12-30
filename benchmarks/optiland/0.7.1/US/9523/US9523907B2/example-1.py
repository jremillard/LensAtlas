"""Projection zoom lens, 20 elements, -12.483 mm, f/2.795 to 3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 32
EPD = 0.63  # no value depends on it

POSITIONS = {  # d17, d23, d38
    1: (15.684, 28.135, 0.5),
    2: (23.479, 5.17, 15.671),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.3292e-05, -7.0158e-08, 1.2068e-10, -9.9806e-14),
    3: (0.0, -3.9589e-05, 6.3132e-09, -1.4512e-10, 3.0841e-13),
    24: (0.0, 6.5477e-07, -2.6048e-10, 1.0455e-13, -2.2608e-16),
    38: (0.0, 3.1938e-06, 4.8112e-09, 2.5426e-12, 3.283e-14),
}  # fmt: skip


def rows(d17, d23, d38):
    """Surfaces 1 to 40: radius, thickness, index."""
    return [
        (150.421, 2.8, 1.487),  # 1
        (19.992, 5.666, None),
        (19.569, 2.108, 1.762),
        (16.853, 10.545, None),
        (-41.019, 0.7, 1.487),  # 5
        (27.431, 3.0, None),
        (37.089, 7.337, 1.835),
        (-36.653, 18.634, None),
        (135.681, 3.877, 1.713),
        (-12.0, 0.7, 1.762),  # 10
        (-42.605, 7.154, None),
        (116.771, 0.852, 1.755),
        (32.429, 1.948, None),
        (104.561, 3.798, 1.755),
        (-38.697, 16.077, None),  # 15
        (57.511, 4.761, 1.651),
        (-659.653, d17, None),
        (50.095, 7.248, 1.762),
        (-158.093, 11.488, None),
        (-31.977, 0.926, 1.808),  # 20
        (-834.341, 4.775, None),
        (-95.142, 8.048, 1.762),
        (-37.231, d23, None),
        (86.306, 5.158, 1.8),
        (-191.918, 13.629, None),  # 25
        (26.547, 3.954, 1.788),
        (57.698, 0.664, None),
        (18.469, 6.737, 1.651),
        (95.036, 0.5, None),
        (63.454, 1.727, 1.808),  # 30
        (10.685, 5.754, None),
        (INF, 5.432, None),
        (-10.153, 1.182, 1.808),
        (-91.353, 3.438, None),
        (-31.916, 5.3, 1.816),  # 35
        (-20.608, 3.243, None),
        (-218.589, 6.521, 1.772),
        (-23.497, d38, None),
        (52.135, 4.241, 1.772),
        (361.07, 40.0, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9523907B2/example-1")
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
