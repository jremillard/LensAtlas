"""Zoom lens for a copying machine, 5 elements, 209.6 to 185.5 mm, f/7 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d9, d11
    1: (1.923, 4.143, 394.9446),
    2: (15.246, 17.92, 243.2195),
    3: (15.0, 18.188, 520.4978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.503e-07, 2.594e-10, -2.873e-13, 1.597e-23),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 11: radius, thickness, index."""
    return [
        (-122.13, 3.8, 1.5407),  # 1
        (-382.93, d2, None),
        (45.06, 8.3, 1.713),
        (78.62, 6.3, None),
        (-325.15, 3.6, 1.5927),  # 5
        (42.98, 3.0, None),
        (INF, 0.5, None),
        (65.26, 4.3, 1.7725),
        (-122.69, d9, None),
        (193.76, 5.0, 1.5168),  # 10
        (91.19, d11, None),  # 11
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5600489A/embodiment-7")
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
