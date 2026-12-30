"""Miniature camera lens, 3 elements, 3.965 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.012129, 0.0031044, -0.0011652, 0.00019214),
    2: (0.0, 0.10276, 0.019545, -0.0073712, 0.055142),
    4: (0.0, 0.04595, 0.0047759, 0.0079466, -0.012984),
    5: (-0.88909, 0.12806, -0.070237, 0.026286, -0.0027364),
    6: (0.0, -0.085336, 0.025832, -0.0089579, 0.00067422),
    7: (-6.0, -0.052773, 0.017861, -0.0046675, 0.0004322),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.638, 1.569, 1.5834),  # 1
    (3.303, 0.394, None),
    (INF, 0.2, None),
    (4.256, 2.649, 1.53048),
    (-1.065, 0.1, None),  # 5
    (19.154, 0.799, 1.5834),
    (1.266, 1.0, None),
    (INF, 0.5, 1.5168),
    (INF, 0.761833, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-12")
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
