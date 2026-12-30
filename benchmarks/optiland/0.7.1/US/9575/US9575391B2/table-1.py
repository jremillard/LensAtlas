"""Zoom lens, 23 elements, 24.3 to 294.95 mm, f/4.5 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d16, d17, d18, d28, d33, d42
    1: (2.33, 17.22, 18.0, 10.0, 1.25, 14.09, 38.7542),
    2: (32.83, 9.2, 1.08, 0.0, 12.04, 3.3, 91.75017),
    3: (93.55, 0.5, 1.0, 0.0, 14.34, 1.0, 92.44565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.8662e-05, -3.04876e-08, 1.60015e-11, -6.99764e-15),
    7: (0.0, 8.50229e-06, 4.56149e-08, -6.92293e-11, 1.18149e-12),
    8: (0.0, -4.1952e-06, 2.70106e-08, 1.2129e-10, 2.285e-13),
    28: (0.0, 8.33882e-06, -1.20374e-08, 2.87452e-11, -5.98571e-14),
    29: (0.0, 4.12934e-06, -1.25462e-08, 7.22837e-11, -1.38628e-13),
}  # fmt: skip


def rows(d5, d16, d17, d18, d28, d33, d42):
    """Surfaces 1 to 42: radius, thickness, index."""
    return [
        (262.675, 2.0, 1.883),  # 1
        (86.266, 9.15, 1.497),
        (-448.626, 0.15, None),
        (83.266, 6.85, 1.59522),
        (829.784, d5, None),  # 5
        (INF, 1.6, 1.854),
        (22.011, 4.47, None),
        (134.326, 1.4, 1.7725),
        (48.634, 2.27, None),
        (-118.847, 1.2, 1.76385),  # 10
        (49.293, 4.06, 1.72047),
        (-57.532, 2.17, None),
        (-21.928, 1.2, 1.59522),
        (-116.471, 0.15, None),
        (186.806, 3.04, 1.85478),  # 15
        (-77.228, d16, None),
        (INF, d17, None),
        (INF, d18, None),
        (63.157, 2.79, 1.68893),
        (202.862, 0.15, None),  # 20
        (45.469, 3.96, 1.59522),
        (474.814, 0.15, None),
        (40.003, 5.16, 1.48749),
        (-247.814, 1.5, 2.001),
        (260.527, 0.25, None),  # 25
        (37.94, 1.5, 2.001),
        (18.728, 7.67, 1.58313),
        (-114.48, d28, None),
        (-110.893, 1.1, 1.854),
        (109.268, 1.0, None),  # 30
        (-156.672, 1.1, 1.883),
        (25.208, 3.36, 1.84666),
        (196.182, d33, None),
        (43.435, 6.52, 1.59522),
        (-69.776, 0.15, None),  # 35
        (87.533, 1.4, 2.001),
        (22.893, 5.63, 1.43875),
        (36.202, 1.06, None),
        (37.27, 7.43, 1.64769),
        (-65.462, 2.48, None),  # 40
        (-29.375, 1.6, 1.883),
        (-47.471, d42, None),  # 42
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9575391B2/table-1")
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
