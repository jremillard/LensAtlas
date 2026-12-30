"""Zoom lens, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (13.571, 8.921719),
    2: (6.9828, 26.343523),
    3: (2.39, 53.414446),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.3024, -7.2477e-05, -4.5871e-07, -2.8035e-09, -2.3705e-11),
    7: (0.0, 2.8342e-05, 5.3354e-07, -4.7826e-09, 5.1792e-11),
    9: (0.0, 3.8979e-05, -2.6114e-07, 6.5227e-09, -1.36e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (22.8111, 2.972, 1.49241),  # 1
        (22.707, 4.378, None),
        (76.6091, 1.488, 1.76182),
        (17.0366, 6.327, 1.53172),
        (-13.858, 1.02, None),  # 5
        (INF, d6, None),
        (-35.9097, 2.8, 1.58144),
        (-19.1747, 4.016, None),
        (-10.5833, 1.5, 1.617),
        (-136.4889, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541773A/example-3")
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
