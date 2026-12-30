"""Zoom lens, 9 elements, 3.2709 to 9.4082 mm, f/2.8073 to 4.9727. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14, d16, d20
    1: (1.38761, 7.17738, 6.68143, 1.14079, 1.21121, 0.90026),
    2: (5.87153, 2.68886, 4.73249, 3.12406, 1.19657, 0.88113),
    3: (7.66619, 0.89882, 0.9978, 6.83407, 1.20159, 0.90016),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00045902, -2.6743e-06, 1.3133e-08),
    3: (0.0, -0.00019867, -1.6733e-06, 4.5618e-08),
    5: (0.0, 0.0012906, 4.4242e-05, -1.1377e-06),
    6: (0.0, 0.0003877, 8.2848e-05, -6.2566e-07),
    10: (0.0, -0.0002996, -2.163e-05, 4.105e-07),
    11: (0.0, 0.00027796, -2.2527e-05, 3.9507e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (-11.472, 11.3, 1.68893),  # 1
        (INF, 0.15, None),
        (18.7311, 2.4, 1.788),
        (-28.7254, d4, None),
        (-6.8934, 0.8, 1.7432),  # 5
        (10.9555, 0.6, None),
        (24.416, 1.5, 1.84666),
        (-22.894, d8, None),
        (INF, d9, None),
        (8.6848, 2.8019, 1.6935),  # 10
        (-11.8283, 0.15, None),
        (7.6193, 2.0028, 1.6968),
        (-37.5914, 0.7, 1.84666),
        (4.3208, d14, None),
        (7.587, 1.5, 1.6968),  # 15
        (15.1487, d16, None),
        (16.7801, 2.0, 1.6968),
        (INF, 0.7, None),
        (INF, 0.6, 1.51633),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995922B2/embodiment-13")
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
