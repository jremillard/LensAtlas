"""Camera lens, 8 elements, 0.574 mm, f/3.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.029  # no value depends on it

POSITIONS = {  # object distance, d5, d7
    1: (12.0, 0.31, 0.84053),
    2: (2.3, 0.7576, 0.39293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-3.9151, 1.8116, -3.8819, 7.7408, -6.1502, -1.6103e-08),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.25, 1.883),  # 1
        (0.5867, 0.7292, None),
        (-2.9628, 0.25, 1.7725),
        (1.8141, 0.64, 1.84666),
        (-3.6936, d5, None),  # 5
        (1.4089, 0.5984, 1.6516),
        (1.5806, d7, None),
        (INF, 0.1, None),
        (3.0016, 0.33, 1.497),
        (-2.8548, 0.2, None),  # 10
        (3.227, 0.5193, 1.497),
        (-0.95, 0.5877, 1.84666),
        (-1.986, 0.2, None),
        (INF, 0.4, 1.51633),
        (INF, 1.8314, None),  # 15
        (1.499, 0.4755, 1.6516),
        (INF, 0.3, 1.51633),
        (INF, 0.0256, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12066603B2/example-12")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
