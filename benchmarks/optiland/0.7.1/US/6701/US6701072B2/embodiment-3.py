"""Zoom lens, 7 elements, 28.5 to 96.6 mm, f/4.7 to 12.2. Optiland 0.7.1.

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

POSITIONS = {  # d4, d11, d15
    1: (4.55, 10.44, 6.316963),
    2: (10.58, 5.01, 24.31266),
    3: (16.47, 1.81, 49.36422),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -0.00012883, -8.635e-07, 3.7816e-08, -8.382e-10),
    12: (0.0, 7.864e-05, 6.754e-07, -7.2079e-09, 4.6708e-11),
}  # fmt: skip


def rows(d4, d11, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-29.7766, 1.8897, 1.84666),  # 1
        (-52.7655, 0.2005, None),
        (25.5122, 2.9281, 1.51633),
        (-64.0366, d4, None),
        (INF, 1.3, None),  # 5
        (-11.5267, 3.0242, 1.7432),
        (-128.8692, 0.1, None),
        (25.8951, 2.7952, 1.51742),
        (-18.6316, 0.2574, None),
        (-180.2551, 2.7144, 1.58313),  # 10
        (-13.5694, d11, None),
        (-23.9971, 2.5, 1.52542),
        (-22.2582, 2.7767, None),
        (-11.9656, 1.6, 1.79952),
        (-195.1772, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6701072B2/embodiment-3")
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
