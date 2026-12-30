"""Endoscope objective, 7 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (0.0, -0.011242),
    13: (0.0, -0.054135),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.3333, 0.7333, 1.49109),  # 1
    (3.6471, 1.073, None),
    (2240.3652, 2.1988, 1.788),
    (1.2225, 1.0494, None),
    (INF, 0.1241, None),  # 5
    (-77.6317, 1.238, 1.58913),
    (-1.9899, 0.7377, None),
    (-6.0607, 1.3244, 1.58913),
    (-2.7972, 0.1333, None),
    (4.3283, 2.1067, 1.618),  # 10
    (-2.22, 0.4667, 1.84666),
    (-16.4147, 0.9325, None),
    (2.0725, 1.9851, 1.49109),
    (INF, -0.04697874, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867546A/embodiment-9")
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
