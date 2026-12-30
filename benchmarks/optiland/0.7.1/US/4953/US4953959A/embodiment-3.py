"""Laser disc lens, 2 elements, 4.3 mm, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5453, 0.0005651, -1.6865e-05, -5.9803e-06, -5.6439e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (203.2358, 2.0, 1.51072),  # 1
    (-24.2958, 4.0, None),
    (2.5601, 2.0, 1.57219),
    (-48.2263, 1.877, None),
    (INF, 1.2, 1.553),  # 5
    (INF, 0.0003006891, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4953959A/embodiment-3")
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
