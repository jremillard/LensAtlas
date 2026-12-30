"""Miniature camera lens, 3 elements, 3.7 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-16.1821, 0.126339, -0.149453, 0.121928, -0.0759444),
    3: (-6.29733, -0.170865, 0.0669123, -0.0354099, 0.00645041),
    4: (-3.46803, -0.175461, 0.175124, -0.103858, 0.0337914),
    5: (87.1851, -0.0994954, 0.11173, -0.0514524, 0.0129992),
    6: (-5.81742, 0.00406992, -0.00985788, -0.00220726, 0.000706212),
    7: (-12.8505, 0.0520884, -0.0400771, 0.0089736, -0.000809832),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.33, None),  # 1
    (2.415, 1.5, 1.58913),
    (-1.231, 0.18, None),
    (-0.739, 0.8, 1.81474),
    (-13.424, 0.15, None),  # 5
    (1.251, 1.1, 1.6935),
    (6.116, 1.88, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-15")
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
