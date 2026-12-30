"""Miniature camera lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.112, 0.0708, 0.0585, -0.0509, 0.067),
    4: (3.763, 0.0502, 0.118, -0.203, 0.401),
    5: (-5.693, -0.132, -0.0225, 0.0521, -0.0212),
    8: (0.123, 0.0431, -0.0175, 0.045, -0.00243),
    9: (-5.282, -0.118, 0.089, -0.0209, 0.00165),
    12: (-10.0, 0.0307, -0.0315, 0.00773, -0.000659),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.263, 0.477, 1.51),  # 1
    (INF, 0.4, 1.52),
    (INF, 0.072, 1.6),
    (4.054, 0.601, None),
    (-2.887, 0.07, 1.6),  # 5
    (INF, 0.401, 1.52),
    (INF, 0.5, 1.6),
    (-1.499, 0.693, None),
    (-1.44, 0.07, 1.6),
    (INF, 0.4, 1.52),  # 10
    (INF, 0.457, 1.6),
    (-1100.42, 0.207, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9158095B2/example-3")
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
