"""Endoscope objective, 6 elements, 1 mm, f/6.42. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.1815, -0.026834, 0.0),
    11: (-1.3237, 0.0043451, -0.0014583, -0.00026273),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3079, 1.7682),  # 1
    (1.2767, 0.4803, None),
    (2.5821, 0.2463, 1.78472),
    (0.8572, 0.3796, None),
    (INF, 1.8645, 1.7725),  # 5
    (INF, 4.1658, 1.7725),
    (-3.3283, 1.3009, None),
    (4.9327, 1.9317, 1.51633),
    (-4.4815, 1.114, 1.80518),
    (INF, 1.5405, 1.56384),  # 10
    (-4.9443, 4.80195, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5424877A/embodiment-8")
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
