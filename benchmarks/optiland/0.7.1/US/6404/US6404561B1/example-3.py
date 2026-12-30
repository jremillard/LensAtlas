"""Zoom lens, 15 elements, 7.14 to 68.6 mm, f/2.33 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24, d30, d32
    1: (0.9, 30.489, 1.898, 0.46, 1.0, 3.691513),
    2: (30.274, 7.35, 3.215, 0.321, 7.634, 3.70808),
    3: (52.572, 0.5, 15.554, 9.254, 6.206, 3.681336),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 3.4691e-06, -7.3603e-08, 5.3336e-10),
    7: (0.0, -2.3921e-05, -2.4238e-07, -3.7119e-09),
    17: (0.0, -0.00029274, 7.6183e-06, -9.5192e-08),
    18: (0.0, -0.000122, 8.2935e-06, -1.0737e-07),
}  # fmt: skip


def rows(d5, d13, d20, d24, d30, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (81.973, 1.4, 1.847),  # 1
        (61.207, 5.961, 1.4931),
        (856.502, 0.1, None),
        (45.555, 4.773, 1.4931),
        (103.248, d5, None),  # 5
        (32.565, 1.8, 1.7725),
        (10.16, 6.937, None),
        (-34.736, 1.1, 1.71218),
        (32.109, 0.1, None),
        (23.896, 3.352, 1.84666),  # 10
        (-113.596, 2.273, None),
        (-15.197, 1.077, 1.4931),
        (-35.767, d13, None),
        (INF, 0.0, None),
        (12.732, 2.253, 1.75847),  # 15
        (-343.551, 4.695, None),
        (-26.163, 1.5, 1.67227),
        (12.288, 0.685, None),
        (13.47, 2.599, 1.48749),
        (-17.432, d20, None),  # 20
        (3425.596, 0.899, 1.63197),
        (22.225, 0.827, None),
        (-596.274, 1.5, 1.7545),
        (-54.401, d24, None),
        (20.563, 4.14, 1.7545),  # 25
        (-33.868, 0.129, None),
        (-29.329, 2.8, 1.64867),
        (26.044, 0.101, None),
        (27.832, 4.882, 1.7985),
        (876.079, d30, None),  # 30
        (INF, 3.0, 1.5168),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6404561B1/example-3")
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
