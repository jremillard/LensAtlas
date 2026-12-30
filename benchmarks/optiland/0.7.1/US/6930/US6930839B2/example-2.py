"""Zoom lens, 6 elements, 5.6 to 16.1 mm, f/2.95 to 4.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d7, d9, d15
    1: (20.351, 6.049, 0.8, 0.9981267),
    2: (5.732, 6.611, 9.345, 0.9976419),
    3: (3.353, 6.879, 13.337, 0.9981483),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.3439e-05, 6.8501e-06, -6.6696e-08, -1.7038e-10),
    2: (0.0, -0.00047028, 6.9477e-07, 6.6535e-07, -1.58e-08),
    6: (0.0, 0.00059417, 4.6685e-05, -7.7214e-06, 3.9203e-07),
    7: (0.0, 0.0012314, 8.0651e-05, -1.0222e-05, 5.547e-07),
    12: (0.0, -0.00059528, -1.0325e-05, -1.417e-07, -3.1345e-07),
    13: (0.0, -0.00055636, 0.00013842, -2.0578e-05, 3.6116e-07),
}  # fmt: skip


def rows(d2, d7, d9, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-24.0, 1.2, 1.4931),  # 1
        (8.123, d2, None),
        (6.991, 2.638, 1.72375),
        (-34.74, 0.9, None),
        (INF, 1.0, None),  # 5
        (-9.988, 0.8, 1.84666),
        (247.216, d7, None),
        (16.911, 1.806, 1.77436),
        (-46.007, d9, None),
        (9.008, 0.8, 1.84666),  # 10
        (4.749, 0.301, None),
        (5.048, 3.555, 1.5251),
        (21.908, 0.8, None),
        (INF, 2.0, 1.5168),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6930839B2/example-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
