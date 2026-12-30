"""Camera lens, 4 elements, 4.65 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (83.9056, -0.0795109, 0.0090704, -0.136266, 0.0, 0.0),
    2: (0.262549, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.696564, 0.0536294, 0.0215506, -0.00190238, 0.0, 0.0),
    4: (-52.5529, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-44.3794, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-4.37267, -0.0458027, 0.0219871, -0.00390408, 0.000367144, -1.40145e-05),
    7: (-2.71095, -0.050228, 0.0103605, -0.00155149, 5.49648e-05, -7.61123e-06),
    8: (-5.60134, -0.0364013, 0.00519954, -0.000512102, -3.55924e-05, 4.52479e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.236, 1.28, 1.53175),  # 1
    (-1.651, 0.58, None),
    (-1.094, 0.65, 1.583),
    (-7.018, 0.17, None),
    (-3.852, 1.07, 1.53175),  # 5
    (-1.674, 0.15, None),
    (1.981, 0.74, 1.53175),
    (1.681, 1.29, None),
    (INF, 0.47, 1.5488),
    (INF, 0.2, None),  # 10
    (INF, 0.3, 1.51633),
    (INF, 0.4924461, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012765B2/example-1")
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
