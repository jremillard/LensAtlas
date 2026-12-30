"""Zoom lens, 6 elements, 28.94 to 67.71 mm, f/4.8 to 10.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (1.42, 7.83, 8.323232),
    2: (4.33, 4.4, 19.883474),
    3: (6.97, 1.97, 36.940943),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.7132, -0.00028908, -8.3638e-06, 1.816e-07, -8.0277e-09),
    10: (0.0, -2.9619e-05, -8.0805e-08, -9.2212e-10, 7.0795e-11),
    11: (0.0, -0.00011805, 9.7094e-08, -9.6707e-09, 9.4618e-11),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (-18.041, 1.0, 1.71736),  # 1
        (-56.536, 0.15, None),
        (24.352, 2.86, 1.51633),
        (-24.352, d4, None),
        (INF, 2.91, None),  # 5
        (-14.029, 3.3, 1.52542),
        (-12.581, 0.39, None),
        (-20.32, 4.31, 1.56883),
        (-9.608, d9, None),
        (-350.64, 2.34, 1.52542),  # 10
        (-162.0, 3.26, None),
        (-12.204, 1.5, 1.7859),
        (456.758, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6940657B2/embodiment-3")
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
