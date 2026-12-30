"""Endoscope objective, 6 elements, 1 mm, f/6.11. Optiland 0.7.1.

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
    3: (0.0, 0.20105, -0.0064797),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2308, 1.769),  # 1
    (INF, 0.1154, None),
    (2.1052, 0.2885, 1.78472),
    (0.4385, 0.2308, None),
    (INF, 0.7933, 1.8061),  # 5
    (INF, 2.2073, 1.8061),
    (-1.2937, 0.1731, None),
    (2.8552, 1.0675, 1.60311),
    (-1.0779, 0.2308, 1.84666),
    (-3.0744, 0.2885, None),  # 10
    (-0.9781, 0.3462, 1.84666),
    (-9.2995, 0.1558, None),
    (2.7005, 0.629, 1.6516),
    (-2.7005, 1.414983, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-3")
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
