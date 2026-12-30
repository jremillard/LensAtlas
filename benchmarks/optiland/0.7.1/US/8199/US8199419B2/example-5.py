"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d8, d14, d18
    1: (1.946, 0.13, 0.072, 0.00143359),
    2: (1.484, 0.273, 0.392, 0.0005701099),
    3: (1.946, 0.118, 0.085, 0.0007680383),
    4: (1.484, 0.255, 0.409, 0.0006968694),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.016976, -0.16264, 0.090641, 0.27356, -0.95014, 0.035903, 1.6281, -1.3184),
}  # fmt: skip


def rows(d3, d8, d14, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (3.89, 0.087, 1.6516),  # 1
        (1.056, 0.008, 1.5277),
        (0.949, d3, None),
        (2.222, 0.202, 1.804),
        (-11.045, 0.353, None),  # 5
        (INF, 1.166, None),
        (30.918, 0.115, 1.7725),
        (-2.643, d8, None),
        (-0.9, 0.054, 1.8467),
        (6.279, 0.08, None),  # 10
        (-1.347, 0.314, 1.713),
        (-1.169, 0.011, None),
        (14.03, 0.323, 1.497),
        (-1.198, d14, None),
        (2.075, 0.249, 1.7725),  # 15
        (1417.836, 0.679, None),
        (INF, 1.206, 1.5163),
        (INF, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199419B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
