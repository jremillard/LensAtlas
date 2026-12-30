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
    1: (18.752, 12.76564),
    2: (8.859, 15.90403),
    3: (1.863, 20.34192),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.54052, -4.1292e-05, -2.6739e-07),
    6: (-1.48198, -1.307e-05, 9.1566e-08),
    12: (-0.048243, -6.2615e-06, 0.0),
    14: (2.3435, -1.4813e-05, 8.3069e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (16.341, 1.1, 1.8061),  # 1
        (8.002, 3.47, None),
        (720.186, 1.5, 1.4997),
        (12.685, 1.09, None),
        (12.882, 2.5, 1.585),  # 5
        (46.704, d6, None),
        (INF, 1.2, 1.49154),
        (INF, 1.5, None),
        (INF, 1.5, None),
        (56.099, 2.7, 1.5168),  # 10
        (-23.232, 0.2, None),
        (9.013, 5.3, 1.49154),
        (-32.337, 0.55, None),
        (-20.562, 3.12, 1.585),
        (7.546, 1.26, None),  # 15
        (16.028, 2.8, 1.5168),
        (-19.28, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5054897A/embodiment-4")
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
