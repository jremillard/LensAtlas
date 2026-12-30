"""Miniature camera lens, 2 elements, 2.374 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.6813, 3.0939, -18.095, 27.086),
    3: (0.0, -0.00086141, 1.2975, -3.9114, 4.6366),
    4: (-0.80344, 0.20973, 0.88754, -1.9835, 1.2315),
    5: (-0.98541, 0.046878, 0.28832, -0.33358, 0.10235),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (-5.278, 0.962, 1.493),
    (-0.786, 0.913, None),
    (-0.591, 0.778, 1.493),
    (-0.783, 0.347, None),  # 5
    (INF, 0.3, 1.55671),
    (INF, 0.5866886, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-4")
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
