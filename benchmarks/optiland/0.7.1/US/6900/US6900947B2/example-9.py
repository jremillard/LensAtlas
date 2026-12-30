"""Zoom lens, 8 elements, 3.7 to 11.1 mm, f/2.8 to 4.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (14.749, 2.521, 0.603, 0.7047918),
    2: (4.896, 3.664, 1.372, 0.7068335),
    3: (0.714, 8.419, 0.6, 0.679724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.057547, 0.00073212, 4.0379e-05, -3.0424e-06, 1.5307e-07, -2.7398e-09),
    6: (-3.3793, -0.0026006, -0.00013413, -7.8171e-06, 7.6194e-06, -1.8804e-06),
    12: (-3.904, 0.00067481, 0.00012901, -1.9512e-05, 1.8944e-06, -7.4522e-08),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (21.845, 1.0, 1.77377),  # 1
        (4.532, 2.285, None),
        (7.397, 1.602, 1.84666),
        (11.705, d4, None),
        (INF, 0.1, None),  # 5
        (8.07, 1.716, 1.58913),
        (-6.828, 0.1, None),
        (33.916, 0.6, 1.84666),
        (10.422, 1.407, 1.8042),
        (-3.231, 1.717, 1.59551),  # 10
        (3.154, d11, None),
        (7.784, 1.2, 1.48749),
        (-32.962, d13, None),
        (INF, 1.7, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6900947B2/example-9")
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
