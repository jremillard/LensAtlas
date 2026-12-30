"""Video lens, 8 elements, 8.5 to 19 mm, f/2 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.42  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (21.038, 7.716, 0.998083),
    2: (9.565, 11.149, 0.9973894),
    3: (1.891, 16.282, 0.9956067),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-25.8014, 1.8241e-06, 5.449e-07),
    6: (-1331.74, 7.877e-07, 5.1245e-08),
    10: (-0.022586, -6.9179e-06, 2.0174e-07),
    13: (0.060281, 3.8547e-05, -1.799e-06),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (17.406, 1.1, 1.834),  # 1
        (8.306, 2.89, None),
        (-37.102, 1.5, 1.49154),
        (13.451, 1.11, None),
        (13.557, 2.5, 1.585),  # 5
        (671.382, d6, None),
        (INF, 1.5, None),
        (31.829, 2.7, 1.5168),
        (-25.755, 0.2, None),
        (8.692, 5.1, 1.49154),  # 10
        (-38.601, 0.5, None),
        (-19.994, 2.46, 1.585),
        (7.04, 1.25, None),
        (15.485, 2.8, 1.5168),
        (-18.251, d15, None),  # 15
        (INF, 5.0, 1.5168),
        (INF, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5054897A/embodiment-2")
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
