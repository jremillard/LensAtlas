"""Camera lens, 5 elements, 16.419 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.1476, -0.0011945, -1.6293e-05, 5.3488e-07, -1.3831e-08, 2.0354e-10),
    2: (0.0325, -0.0016669, -2.3607e-05, 9.5918e-07, -2.6409e-08, 3.0588e-10),
    4: (0.3973, -0.00012124, -3.083e-06, -1.6891e-07, 3.0946e-09, -1.1695e-10),
    5: (0.0179, 1.9149e-05, -1.7611e-06, -5.922e-08, -5.9614e-10, -1.4531e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.3487, 1.85, 1.59),  # 1
    (6.8457, 0.9491, None),
    (INF, 3.9173, None),
    (29.6908, 3.8175, 1.69),
    (-12.2196, 0.4809, None),  # 5
    (14.4203, 4.3873, 1.57),
    (-16.1011, 3.0115, 1.5),
    (7.3798, 1.7424, None),
    (-17.2551, 5.0013, 1.7),
    (-19.8898, 1.0, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 2.3764, None),
    (INF, 0.5, 1.52),
    (INF, 0.125, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-20")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
