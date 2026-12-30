"""US4033666A: zoom illuminator for transmitted light, first collector. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 6.25  # of the object

POSITIONS = {  # d4, d8
    1: (14.75, 56.25),
    2: (29.75, 41.25),
    3: (53.75, 17.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, 0.000181924, -3.61616e-06, 9.43675e-08, -7.43223e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-32.717, 4.5, 1.523),  # 1
        (-8.0, 0.25, None),
        (21.603, 6.0, 1.523),
        (-9.6065, d4, None),
        (13.48, 4.0, 1.523),  # 5
        (INF, 7.0, None),
        (INF, 4.0, 1.523),
        (-16.0, d8, None),
        (INF, 10.0, None),
        (105.05, 7.5, 1.786),  # 10
        (38.25, 20.0, 1.588),
        (-48.5, 52.0, None),
        (49.75, 12.0, 1.498),
        (-240.07, 65.0, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4033666A/transmitted-light-first-collector")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_collector"] = magnification(lens)
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
print(json.dumps(out))
