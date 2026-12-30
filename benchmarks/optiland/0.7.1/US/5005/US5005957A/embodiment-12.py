"""Endoscope objective, 6 elements, 1 mm, f/6.08. Optiland 0.7.1.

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
    3: (0.0, 0.27896, 1.7497e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1729, 1.769),  # 1
    (INF, 0.1153, None),
    (3.0173, 0.2882, 1.8061),
    (0.4233, 0.2882, None),
    (INF, 1.7036, 1.8061),  # 5
    (INF, 2.1786, 1.8061),
    (-1.9237, 0.2882, None),
    (23.0048, 1.0029, 1.64),
    (-1.065, 0.2478, 1.84666),
    (-2.1708, 2.0402, None),  # 10
    (-0.9691, 0.5764, 1.64769),
    (INF, 0.5648, 1.788),
    (-1.6391, 1.152718, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5005957A/embodiment-12")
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
