"""Miniature camera lens, 4 elements, 6.9 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.000611, 0.0301, 0.0105, -0.0263, 0.0378, 0.0, 0.0),
    2: (-3.52, 0.0652, 0.0289, 0.0475, -0.0815, 0.0, 0.0, 0.0),
    3: (-4.61e+25, 0.193, -0.00894, -0.2, 0.00759, -0.00936, 0.0112, 0.0),
    4: (9.4, 0.2, 0.0371, -0.0979, -0.498, 0.704, 0.0, 0.0),
    5: (0.919, 0.0208, -0.0532, 0.0122, 0.00143, 0.00372, -0.00209, 0.0),
    6: (-9700.0, -0.0314, -0.00214, -6.93e-05, 7.82e-05, 8.49e-05, -3.19e-05, 0.0),
    7: (-306.0, -0.0704, 0.062, -0.0285, 0.00753, -0.00115, 9.53e-05, -3.3e-06),
    8: (0.0, -0.149, 0.0811, -0.024, 0.0039, -0.000324, 1.08e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.328, 0.603, 1.534),  # 1
    (6.817, 0.226, None),
    (-319.518, 0.212, 1.658),
    (3.313, 2.72, None),
    (-2.05, 0.3, 1.547),  # 5
    (16.11, 0.109, None),
    (6.189, 0.828, 1.658),
    (20.0, 0.03, None),
    (INF, 0.11, 1.517),
    (INF, 0.52, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10838172B2/table-1")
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
