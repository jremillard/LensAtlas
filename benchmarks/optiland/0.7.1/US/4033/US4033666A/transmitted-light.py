"""US4033666A: zoom illuminator for transmitted light. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5  # not given in the patent
EPD = 0.96  # no value depends on it
DISTANCE = 5.0  # of the object

POSITIONS = {  # d6, d10
    1: (10.55, 56.25),
    2: (25.55, 41.25),
    3: (49.55, 17.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.99341, -5.0246e-05, -4.3451e-06, 1.1169e-07, -5.745e-10),
    5: (-0.9817, -5.9858e-05, -4.4852e-06, 1.0981e-07, -6.0834e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (INF, 5.0, 1.523),  # 1
        (-9.173, 0.1, None),
        (INF, 5.5, 1.523),
        (-11.185, 0.1, None),
        (15.612, 5.5, 1.523),  # 5
        (-123.354, d6, None),
        (13.48, 4.0, 1.523),
        (INF, 7.0, None),
        (INF, 4.0, 1.523),
        (-16.0, d10, None),  # 10
        (INF, 10.0, None),
        (105.05, 7.5, 1.786),
        (38.25, 20.0, 1.588),
        (-48.5, 52.0, None),
        (49.75, 12.0, 1.498),  # 15
        (-240.07, 65.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4033666A/transmitted-light")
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
