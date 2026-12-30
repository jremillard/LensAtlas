"""Wide-angle projection lens, 21.5 mm, F/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-1.249, 4.418e-06, 2.447e-08, -7.001e-11, 2.413e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.638, 2.2, 1.812),  # 1
    (26.646, 2.92, None),
    (38.834, 6.05, 1.839),
    (-1115.835, 2.47, None),
    (62.993, 1.55, 1.518),  # 5
    (14.301, 6.83, None),
    (-32.483, 1.2, 1.489),
    (28.561, 2.21, None),
    (44.422, 12.94, 1.839),
    (-47.261, 9.3, None),  # 10
    (28.938, 6.03, 1.699),
    (-40.3, 0.1, None),
    (305.787, 1.2, 1.624),
    (21.61, 7.21, None),
    (-15.35, 1.05, 1.768),  # 15
    (39.21, 6.98, 1.605),
    (-25.194, 0.2, None),
    (-1602.563, 3.4, 1.527),
    (-35.0877192982, 0.1, None),
    (56.824, 6.3, 1.705),  # 20
    (-44.379, 3.84, None),
    (INF, 25.61, 1.518),
    (INF, 0.09, None),
    (INF, 0.23, 1.763),
    (INF, 0.09, None),  # 25
    (INF, 0.5, 1.542),
    (INF, 0.09, None),
    (INF, 0.37, 1.462),
    (INF, 4.727003, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6671102B2/example-2")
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
