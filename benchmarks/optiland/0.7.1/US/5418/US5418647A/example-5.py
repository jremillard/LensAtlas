"""Zoom lens, 4 elements, 39.08 to 58.88 mm, f/5.4 to 8.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (23.49, 10.652801),
    2: (18.46, 22.287276),
    3: (15.15, 33.818762),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.9595, -0.00010402, -5.8816e-07, 0.0),
    4: (-7.1268, -8.7871e-05, 1.2684e-06, 0.0),
    7: (0.0, -1.7132e-05, -5.2534e-08, 5.1979e-10),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius, thickness, index."""
    return [
        (51.085, 1.5, 1.583),  # 1
        (27.686, 2.0, None),
        (-15.695, 1.5, 1.583),
        (-21.513, 3.0, None),
        (49.394, 3.0, 1.48749),  # 5
        (-12.98, d6, None),
        (-15.737, 2.0, 1.492),
        (-322.23, d8, None),  # 8
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5418647A/example-5")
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
