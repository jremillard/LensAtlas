"""Zoom lens, 6 elements, 5.056 to 8.932 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.25  # no value depends on it

POSITIONS = {  # d2, d9, d13
    1: (5.639, 2.44, 0.5),
    2: (2.759, 5.32, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.998414, -0.00430239, 8.52077e-05, 2.06663e-05, -2.36851e-07),
    2: (-7.018141, 0.00844452, -0.00132563, 8.41895e-05, 1.47235e-05),
    5: (3.549282, 0.0120077, -0.0127473, 0.0135419, -0.00508264),
    8: (-0.668731, -0.031321, -0.0224909, -0.00504784, 0.00264617),
    9: (2.530066, -0.00620857, -0.0437533, 0.0203316, -0.00847188),
}  # fmt: skip


def rows(d2, d9, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (19.995, 0.6, 1.543),  # 1
        (3.857, d2, None),
        (2.499, 1.135, 1.803),
        (-9.978, 0.04, 1.52),
        (-9.978, 0.466, None),  # 5
        (-6.501, 0.6, 1.847),
        (3.008, 0.193, None),
        (2.456, 0.72, 1.525),
        (2.918, d9, None),
        (11.742, 1.67, 1.713),  # 10
        (-11.742, 0.698, None),
        (INF, 0.3, 1.517),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046453B1/embodiment-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
