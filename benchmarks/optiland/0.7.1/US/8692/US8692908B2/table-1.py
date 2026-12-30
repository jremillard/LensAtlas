"""Zoom lens, 8 elements, 3.52 to 8.88 mm, f/2.1 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.18  # no value depends on it

POSITIONS = {  # d6, d7, d12, d17
    1: (11.5, 7.75, 2.4, 3.454542),
    2: (3.23, 4.15, 6.0, 3.456906),
    3: (2.33, 1.2, 8.95, 3.458507),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.627256, -0.000146455, 3.29397e-06, -6.85706e-08),
}  # fmt: skip


def rows(d6, d7, d12, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (500.0, 1.0, 1.48749),  # 1
        (7.20738, 2.74315, None),
        (-179.539, 1.0, 1.48749),
        (10.49384, 2.37, None),
        (9.29148, 1.6, 1.761821),  # 5
        (12.36689, d6, None),
        (INF, d7, None),
        (6.2371, 2.5, 1.6935),
        (INF, 0.8, 1.698947),
        (6.16765, 0.471, None),  # 10
        (14.8436, 2.4, 1.603112),
        (-10.2412, d12, None),
        (52.4, 2.0, 1.696797),
        (-8.6, 0.8, 1.805181),
        (-32.9, 1.4, None),  # 15
        (INF, 2.0, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8692908B2/table-1")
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
