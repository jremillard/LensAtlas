"""Zoom lens, 8 elements, 6.75 to 17.62 mm, f/2.88 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d10, d13, d17
    1: (15.37, 3.91, 2.36, 1.620546),
    2: (6.05, 3.9, 8.65, 1.619567),
    3: (2.3, 3.52, 15.32, 1.62296),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.24318, 0.000473453, 9.28313e-07, -2.12052e-08, 1.11929e-10),
    8: (0.209553, -0.000519937, -5.60937e-06, -1.03207e-06, 4.79022e-08),
}  # fmt: skip


def rows(d4, d10, d13, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (88.033, 1.5, 1.80238),  # 1
        (5.336, 2.15, None),
        (9.867, 2.14, 1.846659),
        (27.614, d4, None),
        (INF, 0.8, None),  # 5
        (7.073, 2.0, 1.696797),
        (-49.011, 0.2, None),
        (13.188, 2.25, 1.7433),
        (-6.389, 0.7, 1.749497),
        (5.043, d10, None),  # 10
        (181.307, 0.6, 1.698947),
        (16.719, 1.8, 1.696797),
        (-30.566, d13, None),
        (18.0, 2.0, 1.513275),
        (-53.888, 1.5, None),  # 15
        (INF, 3.1, 1.51633),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6888683B2/example-4")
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
