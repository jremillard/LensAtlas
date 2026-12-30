"""Endoscope objective, 7 elements, 1 mm, f/3. Optiland 0.7.1.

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
    1: (0.0, 0.025038, 0.0045776),
    16: (0.0, 0.023705, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.9397, 0.3772, 1.883),  # 1
    (0.7949, 0.6186, None),
    (6.9234, 0.264, 1.7725),
    (4.1093, 0.9559, None),
    (2.7606, 0.5281, 1.72825),  # 5
    (-2.2016, 0.0754, None),
    (INF, 0.3167, None),
    (17.2715, 0.8298, 1.58913),
    (-0.8495, 0.3018, 1.80518),
    (-2.4692, 0.0754, None),  # 10
    (INF, 0.3772, 1.53172),
    (INF, 0.0754, None),
    (2.1704, 0.6312, 1.6516),
    (-23.8501, 0.3103, None),
    (-1.5651, 0.2263, 1.84666),  # 15
    (-5.0483, 0.3163, None),
    (INF, 0.7544, 1.54869),
    (INF, -0.087137, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4806001A/embodiment-19")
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
