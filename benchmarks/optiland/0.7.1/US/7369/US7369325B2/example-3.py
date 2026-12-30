"""Zoom lens, 11 elements, 6.455 to 73 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d11, d20, d22, d26
    1: (1.2377, 21.41216, 5.12179, 4.00252, 2.917036),
    2: (30.27108, 5.3944, 9.86494, 7.1866, 2.916805),
    3: (34.87241, 0.9262, 22.349, 2.51739, 2.91647),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.2017, -1.4887e-06, 6.8229e-09),
    13: (-1.4909, -3.5878e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (105.3671, 1.3, 2.00069),  # 1
        (40.5047, 4.2, 1.49782),
        (-229.3012, 0.1, None),
        (40.3105, 3.3, 1.86994),
        (302.7015, d5, None),  # 5
        (-969.6596, 1.0, 1.76684),
        (6.4483, 2.7, None),
        (-18.4419, 1.0, 1.816),
        (59.6186, 0.6191, None),
        (18.7501, 2.0, 1.84666),  # 10
        (-56.0348, d11, None),
        (INF, 0.5, None),
        (12.3233, 2.0, 1.58313),
        (-93.1301, 0.8468, None),
        (7.0019, 2.4, 1.49782),  # 15
        (151.4598, 0.7073, None),
        (77.5884, 1.0, 1.85026),
        (6.0577, 1.0, None),
        (50.2973, 1.5, 1.49782),
        (-16.3952, d20, None),  # 20
        (13.1485, 1.7, 1.49782),
        (61.977, d22, None),
        (INF, 1.65, 1.51633),
        (INF, 0.4, None),
        (INF, 0.5, 1.51633),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7369325B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^2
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
