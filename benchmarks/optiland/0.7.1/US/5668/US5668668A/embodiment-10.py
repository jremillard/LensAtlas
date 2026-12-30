"""Zoom lens, 10 elements, 25.85 to 48.8 mm, f/3.59 to 4.82. Optiland 0.7.1.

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

POSITIONS = {  # d6, d10, d19, d21
    1: (26.10426, 3.47119, 6.72166, 38.041302),
    2: (12.71992, 9.09754, 14.47964, 38.0414),
    3: (1.58658, 8.05943, 26.6511, 38.041564),
}

ASPHERES = {  # surface: K, A8, A10
    2: (-0.2751, 3.6018e-11, -1.8653e-13),
}  # fmt: skip


def rows(d6, d10, d19, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (33.9136, 2.25, 1.64),  # 1
        (14.8847, 8.0, None),
        (57.9384, 1.44, 1.6968),
        (21.4272, 4.14, None),
        (22.6601, 3.6, 1.73038),  # 5
        (39.3975, d6, None),
        (141.9564, 2.2, 1.59319),
        (-30.3117, 0.37, None),
        (-34.146, 0.9, 1.7847),
        (-51.9266, d10, None),  # 10
        (INF, 0.2, None),
        (19.2304, 2.6394, 1.66755),
        (69.8977, 1.9603, None),
        (-42.4063, 5.5739, 1.75692),
        (25.3216, 1.1, None),  # 15
        (138.5052, 3.1182, 1.53996),
        (-22.6525, 2.8, None),
        (-83.5118, 2.3534, 1.5186),
        (-30.5445, d19, None),
        (-21.7666, 1.7864, 1.5168),  # 20
        (-25.1077, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668668A/embodiment-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^2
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
