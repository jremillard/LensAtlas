"""Digital still camera lens, 5 elements, 0.94815 to 1 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.047  # no value depends on it

POSITIONS = {  # d2, d13
    1: (1.1, 0.4319233),
    2: (1.27, 0.4326268),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.157488, 0.0403051, -0.137226),
}  # fmt: skip


def rows(d2, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (6.75, 0.14, 1.696797),  # 1
        (1.003, d2, None),
        (1.197, 0.4, 1.772499),
        (-3.396, 0.2, None),
        (INF, 0.46, None),  # 5
        (-0.539, 0.1, 1.84666),
        (-30.127, 0.06, None),
        (65.281, 0.5, 1.696797),
        (-0.834, 0.04, None),
        (1.723, 0.36, 1.583126),  # 10
        (-3.113, 0.2, None),
        (INF, 0.68, 1.51633),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6236521B1/example-12")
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
print(json.dumps(out))
