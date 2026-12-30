"""Miniature camera lens, 4 elements, 2.466 mm, f/2.4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-28.5, 1.46, -6.93, 22.5, -38.4, 23.3, 0.0),
    2: (-59.3, -0.281, -1.28, 7.1, -12.2, 5.6, 0.0),
    3: (54.5, -0.318, -1.73, 9.06, -14.6, 7.22, 0.0),
    4: (3.28, 0.0837, -0.819, 2.85, -3.27, 1.33, 0.0),
    5: (6.83, 0.292, -0.422, 0.688, -0.63, 0.284, 0.0),
    6: (-4.39, -0.242, 0.349, -0.394, 0.418, -0.166, 0.0),
    7: (-0.498, -0.371, 0.136, 0.0047, -0.0108, 0.00155, -1.39e-05),
    8: (-4.79, -0.172, 0.0768, -0.0246, 0.00365, -0.000129, -2.37e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.2931, 0.466, 1.545),  # 1
    (9.63023, 0.046, None),
    (5.41138, 0.24, 1.651),
    (2.35484, 0.385, None),
    (-2.70416, 0.602, 1.545),  # 5
    (-0.69407, 0.102, None),
    (2.21374, 0.351, 1.545),
    (0.61316, 0.4, None),
    (INF, 0.21, 1.517),
    (INF, 0.459, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9291796B1/embodiment-3")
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
