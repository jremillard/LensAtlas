"""Video lens, 8 elements, 9.28 to 52.5 mm, f/1.88 to 1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (33.978, 3.0, 9.2, 7.0, 6.853242),
    2: (17.464, 19.514, 6.58, 9.62, 6.853693),
    3: (1.999, 34.979, 8.2, 8.0, 6.85406),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00010573, 3.9421e-08, -1.625e-08, 5.8215e-12, -1.2366e-13),
    11: (0.0, 4.067e-05, -7.2951e-07, 1.855e-08, -2.1079e-10, 9.3874e-13),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (41.667, 1.8, 1.84666),  # 1
        (23.981, 1.3, None),
        (25.401, 6.0, 1.7725),
        (-1191.696, d4, None),
        (-54.168, 1.0, 1.7725),  # 5
        (9.816, 2.4, None),
        (15.942, 3.3, 1.84666),
        (34.513, d8, None),
        (INF, 2.0, None),
        (52.632, 3.3, 1.7725),  # 10
        (-63.458, d11, None),
        (46.159, 1.7, 1.84666),
        (13.526, 5.5, 1.713),
        (-24.477, d14, None),
        (INF, 6.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-5")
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
