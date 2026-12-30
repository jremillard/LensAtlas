"""Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d16, d22
    1: (1.6, 0.803, 10.433, 6.993238),
    2: (9.227, 0.849, 4.882, 21.66191),
    3: (14.087, 1.27, 0.8, 45.74012),
}

ASPHERES = {  # surface: K, A4, A6
    16: (-1.9641, -6.4429e-05, 2.5409e-07),
    17: (-6.7912, -6.3682e-05, 9.0433e-07),
}  # fmt: skip


def rows(d6, d10, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (28.1772, 1.0, 1.85026),  # 1
        (15.5712, 0.2, None),
        (15.168, 3.0, 1.6516),
        (29.9623, 0.15, None),
        (18.4297, 2.8, 1.60311),  # 5
        (43.3409, d6, None),
        (-16.3694, 0.8, 1.7725),
        (41.7129, 0.4, None),
        (59.2447, 2.0, 1.84666),
        (-23.6035, d10, None),  # 10
        (INF, 1.0, None),
        (28.6304, 2.2, 1.60311),
        (-34.8042, 0.5, None),
        (-18.282, 0.8, 1.78472),
        (31.5315, 2.8, 1.60311),  # 15
        (-11.869, d16, None),
        (-17.9521, 1.0, 1.7725),
        (2431.4757, 0.15, None),
        (91.2176, 3.4, 1.80518),
        (-32.1803, 4.2, None),  # 20
        (-12.276, 1.2, 1.7725),
        (-34.1634, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5004329A/embodiment-4")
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
