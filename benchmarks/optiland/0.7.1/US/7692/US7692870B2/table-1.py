"""Zoom lens, 12 elements, 1 to 18.777 mm, f/2.87 to 4.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d12, d17, d19, d22, d24
    1: (0.14, 6.451, 1.556, 0.429, 1.908, 1.726, 0.21957),
    2: (2.28, 3.66, 0.028, 2.143, 1.096, 2.538, 0.218569),
    3: (5.451, 1.103, 0.858, 2.829, 0.47, 3.164, 0.216551),
    4: (7.602, 0.582, 0.515, 3.172, 1.951, 1.683, 0.211839),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.3727, -0.00813393, 0.000228368, -0.00126371, 0.00100851),
    20: (1.5265, -0.0107877, 0.00208699, -0.00234305, 0.000675184),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19, d22, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (11.555, 0.317, 1.90366),  # 1
        (6.692, 0.933, 1.497),
        (-786.073, 0.037, None),
        (6.578, 0.528, 1.603),
        (28.615, d5, None),  # 5
        (8.394, 0.131, 1.755),
        (1.493, 0.961, None),
        (-5.924, 0.112, 1.7725),
        (4.435, 0.088, None),
        (3.04, 0.392, 1.92286),  # 10
        (10.735, d11, None),
        (INF, d12, None),
        (2.656, 0.746, 1.618),
        (-6.005, 0.071, None),
        (2.325, 0.339, 1.603),  # 15
        (8.89, 0.112, 1.8061),
        (1.735, d17, None),
        (-4.663, 0.112, 1.8061),
        (-6.843, d19, None),
        (3.582, 0.519, 1.58913),  # 20
        (-3.41, 0.103, 1.92286),
        (-4.897, d22, None),
        (INF, 0.267, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7692870B2/table-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
