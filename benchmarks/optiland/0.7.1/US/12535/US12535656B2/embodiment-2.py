"""Infrared projection lens of three plastic lenses, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-36.754, 0.042437, -1.5496, 10.377, -36.217, 62.83, -42.699),
    3: (0.90959, 0.030633, -0.1492, 0.44256, -0.47628, 0.24742, 0.040845),
    4: (-0.85075, -0.0094484, -0.1555, 0.853, -1.5511, 1.4631, -0.47883),
    5: (-1.0284, 0.012979, -0.070157, 0.11374, -0.099187, 0.042397, -0.0066439),
    6: (-6.3168, 0.039146, -0.013213, 0.00059197, 0.00082005, -0.00019361, 1.3332e-05),
    7: (55.82, -0.041378, 0.03503, -0.017805, 0.0049129, -0.0006802, 3.7468e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.129, None),  # 1
    (-7.232, 1.012, 1.5345),
    (-1.491, 0.572, None),
    (-0.621, 0.949, 1.5345),
    (-0.998, 0.041, None),  # 5
    (2.999, 1.797, 1.5345),
    (-18.676, 1.829, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
