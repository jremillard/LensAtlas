"""Zoom lens, 6 elements, 3.3 to 26.4 mm, f/4.1 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14
    1: (1.174, 8.298, 1.0, 2.973339),
    2: (8.043, 3.306, 3.698, 2.971118),
    3: (15.461, 0.501, 5.51, 2.913688),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, -0.00058808, -7.4948e-05, 5.3484e-05, -1.0135e-05, 7.9335e-07),
    5: (0.0, -0.010663, -0.00024982, -0.0007275, 0.00017883, -3.3604e-05),
    9: (0.0, -0.004555, 0.0039537, -0.0050067, 0.0024452, -0.00048225),
    11: (0.0, 0.014594, -0.000665, -0.0028663, 0.00089083, -0.00018308),
    12: (0.0, 0.038047, 0.0090521, -0.0033435, 0.0016028, 0.00052665),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (15.691, 0.6, 1.80741),  # 1
        (7.793, 2.356, 1.72),
        (139.225, d3, None),
        (-26.981, 0.8, 1.85),
        (2.211, 0.821, None),  # 5
        (4.278, 1.2, 1.7985),
        (18.204, d7, None),
        (INF, 0.4, None),
        (1.906, 1.507, 1.48749),
        (-5.709, 0.1, None),  # 10
        (-6.666, 0.434, 1.80741),
        (10.675, d12, None),
        (INF, 4.0, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6028717A/embodiment-5")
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
