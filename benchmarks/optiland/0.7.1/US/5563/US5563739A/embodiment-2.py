"""Zoom lens, 8 elements, 28.8 to 77.6 mm, f/4.1 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d16
    1: (35.8715, -0.0802, 47.8966),
    2: (12.2288, 9.9199, 57.1971),
    3: (0.8053, 14.9199, 77.3241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-10.3, 6.3775e-06, 4.0743e-10, 1.2946e-11, -2.5797e-15),
}  # fmt: skip


def rows(d7, d15, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (49.116, 1.7, 1.84042),  # 1
        (25.269, 6.0, None),
        (103.853, 0.03, 1.49521),
        (73.0, 1.7, 1.84042),
        (23.539, 6.35, None),  # 5
        (30.899, 4.0, 1.7847),
        (75.6, d7, None),
        (65.073, 2.5, 1.56883),
        (-154.543, 0.1, None),
        (21.001, 3.5, 1.6516),  # 10
        (103.536, 5.7, None),
        (-67.48, 5.0, 1.80458),
        (19.775, 1.0, None),
        (38.998, 3.5, 1.62588),
        (-29.855, d15, None),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5563739A/embodiment-2")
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
