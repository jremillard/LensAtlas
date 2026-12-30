"""Zoom lens, 5 elements, 41.5 to 62.4 mm, f/5.6 to 6.3. Optiland 0.7.1.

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
    1: (17.02, 9.97, 7.996537),
    2: (7.14, 42.36, 8.007318),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.04, 4.65e-06, 8.98e-08, -3.14e-10),
}  # fmt: skip


def rows(d6, d8, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (18.357, 2.18, 1.8044),  # 1
        (-192.648, 1.34, None),
        (-22.0, 1.0, 1.74),
        (14.039, 5.43, None),
        (50.121, 2.2, 1.66998),  # 5
        (-14.582, d6, None),
        (-28.13, 1.0, 1.78472),
        (-161.55, d8, None),
        (61.784, 2.3, 1.49216),
        (170.461, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4721371A/embodiment-2")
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
