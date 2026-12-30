"""Zoom lens, 4 elements, 29 to 49 mm, f/4.1 to 7. Optiland 0.7.1.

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

POSITIONS = {  # d4, d8
    1: (11.242, 6.251323),
    2: (7.374, 15.472411),
    3: (4.4, 27.450653),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.2747, 0.00023311, -8.4227e-08, 1.29e-07),
    5: (-0.68252, 0.00011215, 1.2314e-07, 8.3689e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (-42.102, 2.9, 1.84666),  # 1
        (-348.602, 2.0, None),
        (308.875, 5.8, 1.5168),
        (-9.318, d4, None),
        (-95.091, 2.8, 1.4914),  # 5
        (-173.88, 6.4, None),
        (-9.086, 1.1, 1.744),
        (-19.039, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5327290A/example-43")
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
