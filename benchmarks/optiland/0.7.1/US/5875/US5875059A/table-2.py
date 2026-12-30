"""Zoom lens for a small image sensor, 6 elements, 5.14 to 8.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (6.491, 2.258, 0.8458473),
    2: (2.805, 5.944, 0.6074232),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000574, -1.3153e-05, 5.8848e-07),
    6: (0.0, -0.001694, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (38.432, 1.4, 1.62),  # 1
        (3.714, d2, None),
        (6.993, 1.635, 1.8),
        (-25.576, 2.407, None),
        (INF, 1.111, None),  # 5
        (-103.7344, 0.9, 1.84),
        (6.287, 2.493, 1.62),
        (-6.287, d8, None),
        (INF, 3.02, 1.54),
        (INF, 0.729, None),  # 10
        (INF, 0.762, 1.53),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5875059A/table-2")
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
print(json.dumps(out))
