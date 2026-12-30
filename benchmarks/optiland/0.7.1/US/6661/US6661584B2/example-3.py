"""Zoom lens, 11 elements, 39.1 to 145.5 mm, f/4.5 to 11.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d16, d22
    1: (2.1, 5.26, 12.18, 7.799133),
    2: (5.47, 4.45, 6.37, 28.601906),
    3: (9.82, 4.65, 1.43, 79.697806),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 1.36544e-05, 1.98925e-07, -1.70383e-09),
}  # fmt: skip


def rows(d4, d9, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-22.666, 0.9, 1.72825),  # 1
        (-40.682, 0.15, None),
        (27.758, 2.4, 1.48749),
        (-35.531, d4, None),
        (-48.398, 0.8, 1.6779),  # 5
        (32.421, 0.88, None),
        (66.104, 1.9, 1.805181),
        (-41.927, 0.7, None),
        (INF, d9, None),
        (-11.581, 0.8, 1.612929),  # 10
        (-26.656, 0.46, None),
        (-47.383, 3.98, 1.48749),
        (-18.841, 0.17, None),
        (38.372, 0.9, 1.846659),
        (17.441, 4.89, 1.583126),  # 15
        (-19.145, d16, None),
        (-43.969, 2.9, 1.84666),
        (-17.596, 0.5, None),
        (-17.616, 1.3, 1.772499),
        (147.214, 4.17, None),  # 20
        (-20.882, 1.5, 1.772499),
        (-82.552, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6661584B2/example-3")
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
