"""Retrofocus wide-angle lens, 12 elements, 1 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d21
    1: (INF, 0.74209, 0.14925, 2.30931),
    2: (39.5977, 0.71751, 0.13696, 2.345994),
    3: (9.6147, 0.64273, 0.09957, 2.458152),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.5237, -0.089363, 0.047092, -0.062202, -0.094576),
}  # fmt: skip


def rows(d9, d14, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (3.2706, 0.1269, 1.840421),  # 1
        (0.7073, 0.7463, None),
        (-4.9654, 0.1194, 1.804109),
        (1.0339, 0.4478, 1.5168),
        (-9.0659, 0.0384, None),  # 5
        (178.7856, 0.1343, 1.772789),
        (4.0967, 0.2228, None),
        (2.4144, 0.3358, 1.79504),
        (-4.1672, d9, None),
        (3.7092, 0.1642, 1.4645),  # 10
        (-2.1747, 0.0075, None),
        (1.6014, 0.3731, 1.4645),
        (-1.2749, 0.1493, 1.840421),
        (37.3311, d14, None),
        (INF, 0.1119, None),  # 15
        (7.1753, 0.3731, 1.840421),
        (1.0679, 0.2985, 1.51823),
        (-1.5358, 0.0075, None),
        (-25.2282, 0.0746, 1.80384),
        (0.9805, 0.403, 1.48749),  # 20
        (-1.5409, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805349A/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["image_3"] = focus(lens)
print(json.dumps(out))
