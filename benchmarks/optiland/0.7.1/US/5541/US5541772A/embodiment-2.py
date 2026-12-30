"""Zoom lens, 5 elements, 36.5 to 67 mm, f/6.08 to 11.1667. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (12.4384, 11.45157),
    2: (8.0138, 22.62072),
    3: (3.4885, 43.68182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.906256, -1.47693e-05, -7.99892e-06, 7.87144e-07, -3.07359e-08),
    8: (2.407465, -5.3135e-06, 3.64547e-07, -1.00188e-08, 9.54268e-11),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (-17.28965, 1.4, 1.7552),  # 1
        (-60.33899, 3.01137, None),
        (9.06238, 3.0, 1.5855),
        (7.90708, 0.468163, None),
        (10.94986, 3.330207, 1.491),  # 5
        (-19.75281, d6, None),
        (-68.87535, 3.189951, 1.491),
        (-17.8818, 3.285764, None),
        (-10.29119, 1.4, 1.62299),
        (INF, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5541772A/embodiment-2")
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
