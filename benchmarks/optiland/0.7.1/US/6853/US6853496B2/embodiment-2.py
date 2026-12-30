"""Zoom lens, 9 elements, 7.8 to 39 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16
    1: (0.4, 21.33, 8.65, 1.93),
    2: (5.42, 16.32, 12.44, 0.83),
    3: (11.04, 10.7, 14.32, 1.76),
    4: (18.82, 2.91, 20.73, 2.91),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -5.8725e-05, -7.0038e-07, 2.3474e-09),
    10: (0.0, 3.1463e-05, 4.4216e-06, 3.0287e-07),
    11: (0.0, 0.00025506, 5.4812e-06, 4.1894e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (34.626, 1.0, 1.84666),  # 1
        (23.564, 3.22, 1.72916),
        (1968.636, d3, None),
        (28.492, 0.8, 1.883),
        (7.969, 3.1, None),  # 5
        (-22.619, 0.8, 1.7725),
        (26.502, 0.4, None),
        (13.471, 2.34, 1.84666),
        (114.186, d9, None),
        (10.575, 2.8, 1.58913),  # 10
        (-29.216, 0.1, None),
        (5.71, 2.26, 1.497),
        (9.621, 1.0, 1.84666),
        (4.572, d14, None),
        (13.984, 2.5, 1.6968),  # 15
        (47.948, d16, None),
        (INF, 1.5, 1.51633),
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.8, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6853496B2/embodiment-2")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
