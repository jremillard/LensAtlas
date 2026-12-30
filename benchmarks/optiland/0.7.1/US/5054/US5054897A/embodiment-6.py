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
    1: (19.649, 12.17119),
    2: (9.235, 15.15555),
    3: (1.871, 19.37739),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-150.258, -1.3602e-05, 3.0888e-07),
    5: (0.41074, -3.0093e-06, 1.5012e-07),
    12: (-0.044004, 0.0, 0.0),
    14: (2.26345, -1.4319e-05, 8.9951e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (13.531, 1.0, 1.834),  # 1
        (7.906, 3.49, None),
        (-61.112, 1.6, 1.49154),
        (12.298, 1.07, None),
        (13.018, 2.5, 1.585),  # 5
        (69.377, d6, None),
        (INF, 1.2, 1.49154),
        (INF, 1.5, None),
        (INF, 1.5, None),
        (57.738, 2.8, 1.5168),  # 10
        (-21.996, 0.2, None),
        (8.91, 5.0, 1.49154),
        (-33.652, 0.54, None),
        (-20.629, 3.41, 1.585),
        (7.377, 1.26, None),  # 15
        (15.906, 3.0, 1.5168),
        (-19.62, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5054897A/embodiment-6")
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
