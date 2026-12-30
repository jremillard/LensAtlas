"""Zoom lens, 16 elements, 7.272 to 74.7 mm, f/2.8 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.36006, 54.70456, 17.26301, 1.5, 7.85799, 4.64),
    2: (30.12912, 12.24625, 9.52391, 6.53585, 6.35824, 8.846),
    3: (58.31748, 1.70314, 1.02608, 16.09191, 6.81641, 7.324),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 8.8395e-06, 5.0711e-09, -1.9545e-11),
    18: (0.0, -2.0678e-05, -6.4243e-09, 2.3028e-11),
    27: (0.0, -3.0971e-06, -9.4407e-09, 1.9644e-11),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius, thickness, index."""
    return [
        (80.046, 2.6, 1.84666),  # 1
        (57.369, 0.0798, None),
        (56.8758, 6.9751, 1.497),
        (362.0517, 0.2, None),
        (73.3775, 4.4654, 1.60311),  # 5
        (289.7112, d6, None),
        (177.0825, 1.5, 1.7725),
        (16.8427, 7.9, None),
        (-29.2679, 1.3643, 1.7725),
        (67.6142, 3.5642, None),  # 10
        (117.8157, 4.8943, 1.72825),
        (-31.3298, 0.5, None),
        (-63.4774, 1.0, 1.744),
        (-239.8825, d14, None),
        (-435.4231, 1.268, 1.72825),  # 15
        (514.6994, 1.3139, None),
        (INF, d17, None),
        (20.0387, 5.6776, 1.497),
        (-73.124, 0.1774, None),
        (46.3298, 1.141, 1.8044),  # 20
        (13.8759, 5.4223, 1.60311),
        (-120.002, d22, None),
        (-55.7471, 0.9, 1.51633),
        (11.2108, 1.8651, 1.84666),
        (15.9872, d25, None),  # 25
        (55.1052, 2.9459, 1.497),
        (-28.6459, 0.15, None),
        (69.1964, 4.5501, 1.60311),
        (-13.8791, 1.0, 1.84666),
        (-46.4615, d30, None),  # 30
        (INF, 16.0, 1.51633),
        (INF, 1.0, None),
        (INF, 2.6, 1.54771),
        (INF, 1.0, None),
        (INF, 0.75, 1.51633),  # 35
        (INF, 1.24, None),  # 36
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6594087B2/example-16")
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
