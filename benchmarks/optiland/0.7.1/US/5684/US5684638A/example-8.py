"""Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (15.371, 9.539129),
    2: (7.677, 33.697027),
    3: (3.0, 74.272484),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 7.8327e-05, 5.2404e-07, 3.889e-09, 9.557e-11),
    4: (0.0, 1.0479e-05, 1.4923e-07, -2.4657e-09, -5.4965e-12),
    9: (0.0, 4.255e-05, 2.5721e-07, 5.6118e-10, 0.0),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (117.817, 2.0, 1.79952),  # 1
        (38.828, 2.2, None),
        (109.084, 2.0, 1.7725),
        (45.628, 2.1, None),
        (42.375, 4.0, 1.78472),  # 5
        (25.437, 4.3, 1.58913),
        (-13.642, 1.0, None),
        (INF, d8, None),
        (-59.418, 3.0, 1.58423),
        (-28.815, 4.8, None),  # 10
        (-11.609, 1.8, 1.72916),
        (-59.818, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5684638A/example-8")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
