"""Miniature camera lens, 3 elements, 6 mm, f/4.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-4.1798, 0.0, -0.037487, 0.0, 0.01389, 0.0, -0.0018509, 0.0, 0.00014069),
    4: (-4.0881, 0.0, -0.066236, 0.0, 0.031347, 0.0, -0.0065751, 0.0, 0.000587),
    5: (-4.2406, 0.0036658, -0.038015, 0.030168, -0.012383, 0.006643, -0.0035, 0.00097369, -0.00010569),
    6: (-1.9217, 0.023564, -0.054381, 0.0078752, 0.0082521, -0.0023741, -0.0009, 0.00051435, -7.0501e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.0613, 2.0, 1.755),  # 1
    (22.0996, 1.74, None),
    (-1.5385, 1.0, 1.50869),
    (-1.8678, 0.1, None),
    (2.6527, 1.65, 1.50869),  # 5
    (3.4812, 1.84, None),
    (INF, 1.0, 1.5168),
    (INF, 0.002167, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6961191B2/embodiment-2")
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
