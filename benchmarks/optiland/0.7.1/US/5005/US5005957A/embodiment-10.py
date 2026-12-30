"""Endoscope objective, 7 elements, 1 mm, f/5.259. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.10389, -0.022176),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1325, 1.769),  # 1
    (INF, 0.0883, None),
    (-12.8271, 0.5742, 1.78472),
    (INF, 0.1767, 1.58144),
    (0.53, 0.3534, None),  # 5
    (INF, 1.1318, 1.8061),
    (INF, 3.0025, 1.8061),
    (-1.6269, 0.1325, None),
    (5.9867, 1.3251, 1.603),
    (-1.0538, 0.4417, 1.84666),  # 10
    (-2.8854, 0.6843, None),
    (-1.4437, 0.4417, 1.5927),
    (INF, 1.0159, 1.51728),
    (-1.8947, 1.312203, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-10")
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
