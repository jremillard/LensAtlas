"""Projector zoom lens for a tilting-mirror chip, 21 to 30 mm, F/3, 11 elements. Optiland 0.7.1.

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

POSITIONS = {  # d7, d14
    1: (42.0116, 10.033),
    2: (15.0114, 33.5026),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.639507, -3.53761e-06, -7.96997e-10, -4.74801e-14, 5.54876e-17),
    8: (0.0, -2.64781e-06, -2.77483e-10, -1.85822e-13, 0.0),
}  # fmt: skip


def rows(d7, d14):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (516.185912, 2.9972, 1.5168),  # 1
        (40.333422, 8.89, None),
        (70.512178, 5.0038, 1.4918),
        (41.778428, 10.6934, None),
        (2622.288126, 2.9972, 1.56883),  # 5
        (36.933124, 9.4488, 1.7552),
        (60.684918, d7, None),
        (102.147624, 10.1854, 1.4918),
        (-90.149172, 35.8648, None),
        (-142.05331, 3.9878, 1.7552),  # 10
        (97.80905, 13.589, 1.5168),
        (-65.181226, 2.3368, None),
        (86.388448, 10.8966, 1.62041),
        (-122.901456, d14, None),
        (21.740622, 5.0038, 1.7552),  # 15
        (18.036032, 4.0132, None),
        (INF, 2.0066, None),
        (328.254106, 7.0104, 1.56883),
        (-21.408644, 2.9972, 1.7552),
        (-46.084236, 30.988, None),  # 20
        (INF, 2.9972, 1.487),
        (INF, 0.9906, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6008951A/table-1")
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
out["length_1"] = None  # this program cannot calculate it
out["length_2"] = None  # this program cannot calculate it
print(json.dumps(out))
