"""Video lens, 8 elements, 9 to 18 mm, f/2 to 2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.45  # no value depends on it

POSITIONS = {  # d6, d17
    1: (19.658, 12.8933),
    2: (9.244, 15.87911),
    3: (1.88, 20.10389),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-57.759, -5.9984e-05, 9.4566e-07),
    5: (0.49682, -7.1886e-06, 3.0882e-07),
    12: (-0.058431, 0.0, 0.0),
    14: (3.64553, -2.8212e-05, 1.851e-06),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (12.055, 1.0, 1.834),  # 1
        (7.364, 2.81, None),
        (-35.98, 1.6, 1.49154),
        (12.753, 1.15, None),
        (13.339, 2.5, 1.585),  # 5
        (118.155, d6, None),
        (INF, 1.2, 1.49154),
        (INF, 1.5, None),
        (INF, 1.5, None),
        (39.215, 2.8, 1.5168),  # 10
        (-32.265, 0.2, None),
        (8.683, 5.0, 1.49154),
        (-23.368, 0.54, None),
        (-18.814, 2.59, 1.585),
        (7.269, 1.25, None),  # 15
        (15.053, 3.0, 1.51742),
        (-20.195, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5054897A/embodiment-5")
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
