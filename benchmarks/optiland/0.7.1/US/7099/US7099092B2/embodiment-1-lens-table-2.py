"""Miniature camera lens, 3 elements, 5.19 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-19.0304, 0.0, -0.1655, 0.0, 0.0063197, 0.0, 0.0045407, 0.0, 0.0009546),
    4: (-1.705, 0.0, -0.018965, 0.0, -0.047, 0.0, 0.0030359, 0.0, 0.0032408),
    5: (-1.3226, -0.060937, 0.03472, -0.092292, -0.0033102, 0.024522, 0.00016054, 0.00099774, -0.0017452),
    6: (-1.7561, -0.054837, -0.19481, 0.132, -0.014537, -0.018179, 0.0079283, -0.0010772, 3.8945e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.574, 1.4, 1.713),  # 1
    (13.004, 1.1, None),
    (-2.4725, 1.3, 1.50869),
    (-1.0202, 0.1, None),
    (-51.7886, 0.7, 1.50869),  # 5
    (1.6454, 1.86, None),
    (INF, 0.8, 1.5168),
    (INF, 0.018165, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7099092B2/embodiment-1-lens-table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
