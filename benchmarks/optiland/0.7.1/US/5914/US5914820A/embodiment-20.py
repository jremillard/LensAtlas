"""Zoom lens, 11 elements, 72.5 to 48.3 mm, f/2.97 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d24
    1: (3.0, 20.255, 10.471128),
    2: (19.718, 10.367, 10.470774),
    3: (39.667, 2.5, 10.471138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -1.1319e-06, 1.2489e-10, -4.7125e-13),
    16: (0.0, -9.6751e-07, -7.2732e-10, -6.3656e-13),
}  # fmt: skip


def rows(d4, d10, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (1556.687, 3.0, 1.6968),  # 1
        (43.952, 12.0, None),
        (245.668, 9.1, 1.5834),
        (-263.429, d4, None),
        (73.385, 5.0, 1.618),  # 5
        (-1167.352, 3.0, None),
        (65.715, 3.0, 1.84666),
        (45.705, 2.0, None),
        (58.016, 5.0, 1.618),
        (-249.272, d10, None),  # 10
        (36.07, 6.0, 1.71736),
        (145.958, 2.0, None),
        (602.177, 3.0, 1.7545),
        (30.657, 14.0, None),
        (-407.953, 4.0, 1.84666),  # 15
        (55.298, 10.0, None),
        (210.544, 7.5, 1.5168),
        (-72.462, 0.1, None),
        (232.26, 7.0, 1.5168),
        (-96.967, 0.1, None),  # 20
        (66.285, 8.5, 1.5168),
        (1665.917, 5.0, None),
        (INF, 40.0, 1.5168),
        (INF, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5914820A/embodiment-20")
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
