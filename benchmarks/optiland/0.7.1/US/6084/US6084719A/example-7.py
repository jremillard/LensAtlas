"""Zoom projection lens, 10 elements, 24.34 to 25.75 mm. Optiland 0.7.1.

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

POSITIONS = {  # d6, d14, d22
    1: (42.27, 1.0, 20.804973),
    2: (39.12, 4.14, 20.705242),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.725606, 3.8441e-07, -1.38715e-09, 1.95979e-14, -5.78715e-17),
}  # fmt: skip


def rows(d6, d14, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (54.0, 4.5, 1.49377),  # 1
        (32.5, 7.93, None),
        (51.819, 4.4, 1.7357),
        (28.961, 6.82, None),
        (46.833, 3.5, 1.51793),  # 5
        (30.561, d6, None),
        (46.08, 5.17, 1.82565),
        (-274.595, 0.1, None),
        (INF, 18.11, None),
        (-41.0, 2.6, 1.81419),  # 10
        (42.095, 13.07, 1.54858),
        (-42.735, 0.1, None),
        (144.501, 10.78, 1.62556),
        (-72.394, d14, None),
        (107.729, 5.53, 1.69799),  # 15
        (-454.73, 7.25, None),
        (-41.973, 3.0, 1.8125),
        (-95.146, 0.2, None),
        (82.955, 11.97, 1.69372),
        (-138.603, 3.0, None),  # 20
        (INF, 5.6, 1.492),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6084719A/example-7")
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
