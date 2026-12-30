"""Zoom lens, 5 elements, 41.4 to 62.2 mm, f/5.6 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d10
    1: (16.95, 9.97, 7.904337),
    2: (7.13, 42.26, 7.772429),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.014, 3.38e-06, 8.68e-08, -2.93e-10),
    9: (-0.955, 1.29e-05, -4.81e-08, 4.87e-11),
}  # fmt: skip


def rows(d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (18.201, 2.18, 1.8044),  # 1
        (-197.048, 1.34, None),
        (-22.066, 1.0, 1.74),
        (13.982, 5.43, None),
        (50.582, 2.2, 1.66998),  # 5
        (-14.554, d6, None),
        (-27.378, 1.0, 1.78472),
        (-142.25, d8, None),
        (75.1, 2.3, 1.49216),
        (418.467, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4721371A/embodiment-1")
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
out["f_g2"] = None  # this program cannot calculate it
out["telephoto_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
