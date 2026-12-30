"""Miniature camera lens, 3 elements, 2.34 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.079435, -0.096151, 3.1435, -14.301, 33.932, -0.031789, 0.0, 0.0),
    2: (-16.238, 0.38576, 0.81528, -14.234, 72.528, -0.00053673, 0.0, 0.0),
    4: (-28.819, -0.43727, 0.49101, -8.4982, -10.043, -26.952, 0.0, 0.0),
    5: (-1.0, 0.087719, 1.7864, -3.7696, -10.325, 34.745, 0.0, 0.0),
    6: (-1.0, -0.55425, 0.44479, -0.94161, -1.8466, 0.85416, -13.142, -58.522),
    7: (-21.17, -0.12229, -0.025577, -0.11904, 0.11731, -0.024475, -0.036674, 0.012697),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.722, 0.435, 1.544),  # 1
    (7.773, 0.022, None),
    (INF, 0.11, None),
    (-1.883, 0.508, 1.64),
    (21.213, 0.144, None),  # 5
    (-100.0, 0.98, 1.544),
    (7.546, 0.2, None),
    (INF, 0.2, 1.517),
    (INF, 0.19, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8786964B2/embodiment-6")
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
