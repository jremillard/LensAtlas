"""Endoscope objective, 4 elements, 1 mm, f/2.484. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.045103, 0.026902, 0.047544),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3304, 1.883),  # 1
    (0.7473, 0.5498, None),
    (2.2952, 1.5786, 1.72916),
    (-1.3331, 0.087, None),
    (INF, 0.3478, 1.52287),  # 5
    (INF, 0.0261, None),
    (INF, 0.5391, 1.52),
    (INF, 0.087, None),
    (3.0364, 0.9124, 1.6968),
    (-1.151, 0.2289, 1.84666),  # 10
    (-5.5342, 0.087, None),
    (INF, 0.3478, 1.52287),
    (INF, 0.3688, None),
    (INF, 0.8696, 1.51633),
    (INF, -0.08855049, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296971A/embodiment-11")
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
