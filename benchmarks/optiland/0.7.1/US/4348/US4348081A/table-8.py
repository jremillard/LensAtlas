"""Projection lens for a television tube, 86.06 mm, F/1.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -3.59e-07, -4.365e-11, 2.916e-15, -3.065e-18),
    4: (-5.183, 1.889e-08, -1.168e-12, 3.344e-14, -2.635e-17),
    5: (-5.6, -9.383e-06, 5.695e-09, -2.003e-12, 1.016e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (135.41, 7.32, 1.492),  # 1
    (INF, 72.25, None),
    (80.59, 12.63, 1.492),
    (-120.47, 66.57, None),
    (-33.11, 4.0, 1.492),  # 5
    (INF, 0.0, None),
    (INF, 5.0, 1.522),
    (INF, 0.0, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4348081A/table-8")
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
