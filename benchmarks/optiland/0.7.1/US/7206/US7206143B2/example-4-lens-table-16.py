"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.2823, -0.012738, 0.0068177, -0.010899, 0.0),
    4: (0.0, -0.0057451, 0.018548, -3.8413e-05, 0.0),
    6: (-1143.1884, 0.042933, -0.0095662, 0.00099442, 0.0),
    7: (-1.8506, 0.0023128, 0.0068882, -0.00012398, 0.0),
    8: (-3.7046, -0.0064475, -0.0026524, 0.00069705, -3.8784e-05),
    9: (-2.8662, -0.012113, 6.52e-05, 8.6272e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.2149, 1.0183, 1.52542),
    (-2.8101, 0.2, None),
    (-3.0754, 0.6, 1.58423),
    (4.1691, 0.38, None),  # 5
    (-12.9082, 1.029, 1.52542),
    (-2.8135, 0.3128, None),
    (1.6624, 0.8856, 1.52542),
    (1.4016, 1.5, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2242, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-4-lens-table-16")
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
