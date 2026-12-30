"""Wide endoscope objective F/2.543 with an aspheric surface in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0022454, 0.00015533),
    4: (0.0, 0.0095012, -0.0026639),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.1379, 0.7082, 1.883),  # 1
    (2.8682, 0.9443, None),
    (7.7708, 0.661, 1.49109),
    (2.4614, 1.1331, None),
    (9.4429, 0.9443, 1.80518),  # 5
    (-9.4429, 0.3777, 1.7725),
    (7.1863, 2.644, None),
    (-1.2695, 0.9443, 1.8061),
    (-1.6981, 0.3305, None),
    (INF, 0.0567, None),  # 10
    (-6.5732, 1.2276, 1.58913),
    (-1.2238, 1.1804, 1.66998),
    (-4.2984, 1.5279, None),
    (40.4259, 1.0859, 1.8061),
    (-4.9424, 0.1416, None),  # 15
    (4.017, 1.7941, 1.60311),
    (-4.017, 0.5666, 1.80518),
    (6.6752, 2.3532, None),
    (INF, 0.661, 1.56384),
    (INF, -0.07218936, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-7")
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
