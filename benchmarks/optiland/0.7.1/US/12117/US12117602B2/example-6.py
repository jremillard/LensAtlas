"""Camera lens, 8 elements, 0.704 mm, f/3.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.035  # no value depends on it

POSITIONS = {  # object distance, d4, d6
    1: (15.0, 0.265, 1.2333),
    2: (1.73, 1.03032, 0.46798),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 0.03538, 0.0, 0.07105),
    5: (0.0, -0.01583, 0.042282, 0.016255),
    15: (0.0, 0.0021314, 0.010242, 0.0),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (INF, 0.25, 1.883),  # 1
        (0.7856, 0.65, None),
        (INF, 0.4, 1.494),
        (INF, d4, None),
        (1.9309, 0.4597, 1.497),  # 5
        (2.8631, d6, None),
        (8.2193, 0.5563, 1.72825),
        (-0.8058, 0.3, 1.816),
        (-2.4732, 0.1, None),
        (INF, 0.6013, None),  # 10
        (9.1375, 0.4871, 1.497),
        (-2.2107, 0.257, 1.80518),
        (1.671, 0.6818, 1.497),
        (-1.7198, 0.1, None),
        (2.9755, 0.5709, 1.497),  # 15
        (-5.8213, 0.6, None),
        (INF, 3.2, 1.883),
        (INF, 0.3, 1.51633),
        (INF, 0.0263, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12117602B2/example-6")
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
