"""Zoom lens, 12 elements, 6.33 to 17.89 mm, f/3.61 to 3.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d21, d27
    1: (1.0, 9.51, 5.12, 1.8, 0.014607),
    2: (8.45, 2.07, 2.37, 4.55, 8.8e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.3802766, -0.00027553991, 3.3240069e-06, 5.5701538e-07, -5.0446837e-09),
    16: (-0.0001231, 0.00024724718, 9.0326726e-06, 3.0573193e-07, 1.0336901e-08),
    24: (0.2181633, -0.00010160244, -5.6011557e-06, 5.2695311e-08, 9.2709251e-09),
    25: (-0.411653, -9.1744522e-05, -2.0826097e-05, 3.0080938e-07, -2.3342253e-08),
}  # fmt: skip


def rows(d8, d13, d18, d21, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (43.544, 0.85, 1.92286),  # 1
        (16.0813, 2.39, None),
        (INF, 11.0, 1.83481),
        (INF, 0.1, None),
        (INF, 2.5, 1.72916),  # 5
        (-29.9463, 0.1, None),
        (15.5242, 2.6, 1.6516),
        (-146.4572, d8, None),
        (-27.8128, 0.65, 1.804),
        (6.8198, 1.22, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (6.5415, 1.78, 1.84666),
        (34.7274, d13, None),
        (INF, 0.5, None),
        (5.7286, 2.02, 1.50842),  # 15
        (-28.4053, 0.3, None),
        (6.7366, 0.6, 1.84666),
        (5.0413, d18, None),
        (7.7654, 0.6, 1.92286),
        (4.9912, 2.68, 1.48749),  # 20
        (-53.1342, d21, None),
        (329.681, 1.35, 1.48749),
        (-27.6498, 1.5, None),
        (-7.0002, 0.8, 1.56865),
        (-11.8557, 3.92, None),  # 25
        (INF, 1.0, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7068429B1/embodiment-12")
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
print(json.dumps(out))
