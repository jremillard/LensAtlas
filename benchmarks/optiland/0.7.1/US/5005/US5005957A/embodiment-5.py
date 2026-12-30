"""Endoscope objective, 6 elements, 1 mm, f/8.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.059647, -0.0061002),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2336, 1.769),  # 1
    (INF, 0.1168, None),
    (4.2913, 1.0121, 1.78472),
    (0.4439, 0.2336, None),
    (INF, 1.5341, 1.8061),  # 5
    (INF, 1.5029, 1.8061),
    (-1.3094, 0.1752, None),
    (2.8898, 1.0805, 1.60311),
    (-1.091, 0.2336, 1.84666),
    (-3.1118, 0.292, None),  # 10
    (-0.99, 0.3504, 1.84666),
    (-9.4124, 0.1577, None),
    (2.7333, 0.6366, 1.6516),
    (-2.7333, 1.589178, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-5")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
