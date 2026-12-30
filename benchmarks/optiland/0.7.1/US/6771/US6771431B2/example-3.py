"""Zoom lens, 9 elements, 1 to 2.87 mm, f/2.79 to 4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d19
    1: (2.62, 0.66, 0.419441),
    2: (0.84, 2.3, 0.420057),
    3: (0.39, 3.49, 0.422333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.103774, -0.0883951, -0.106559, 0.106695, -0.549767),
}  # fmt: skip


def rows(d8, d14, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (5.422, 0.73, 1.603112),  # 1
        (-24.867, 0.07, None),
        (3.755, 0.15, 1.712995),
        (1.79, 0.53, None),
        (-5.084, 0.15, 1.670029),  # 5
        (1.447, 0.38, None),
        (1.789, 0.33, 1.805181),
        (2.775, d8, None),
        (0.885, 0.4, 1.7433),
        (0.836, 0.18, None),  # 10
        (INF, 0.09, None),
        (3.946, 0.36, 1.696797),
        (-1.178, 0.09, 1.84666),
        (-2.204, d14, None),
        (5.136, 0.3, 1.772499),  # 15
        (-2.284, 0.09, 1.84666),
        (-7.559, 0.75, None),
        (INF, 0.36, 1.51633),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6771431B2/example-3")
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
