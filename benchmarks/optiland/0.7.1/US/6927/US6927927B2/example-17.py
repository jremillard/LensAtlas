"""Miniature camera lens, 3 elements, 5.414 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.83206, 0.0043888, 0.00028598, 0.00032325, -0.00024401),
    2: (-8.3024, -0.0029787, -0.0020862, -0.0010682, 0.00034571),
    4: (0.2492, 0.0029931, -0.049256, 0.023979, 0.00079079),
    5: (-0.46325, -0.02329, 0.0052301, 0.0010769, 0.00044801),
    6: (1.0, -0.066312, 0.015524, -0.0015169, -3.8654e-05),
    7: (-7.0, -0.025548, 0.0014515, -2.5702e-05, -8.0128e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.566, 1.227, 1.53048),  # 1
    (18.606, 0.369, None),
    (INF, 0.935, None),
    (-1.834, 1.208, 1.53048),
    (-1.611, 0.1, None),  # 5
    (7.215, 1.581, 1.5834),
    (2.841, 0.5, None),
    (INF, 0.5, 1.5168),
    (INF, 0.8888677, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6927927B2/example-17")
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
