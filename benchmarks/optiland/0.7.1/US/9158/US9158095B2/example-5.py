"""Miniature camera lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.197, -0.0159, -0.00428, -0.0017, -0.00554),
    5: (6.623, 0.0589, -0.000267, 0.104, -0.0205),
    6: (-10.0, -0.0382, -0.0164, -0.00924, -0.00723),
    7: (3.191, 0.0114, -0.0344, 0.0163, -0.00301),
    8: (-0.776, -0.0234, -0.0609, 0.0548, -0.0119),
    9: (-10.0, -0.0536, -0.00461, 0.00397, -0.000539),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.336, 0.755, 1.51),  # 1
    (-6.356, 0.04, 1.6),
    (INF, 0.5, 1.53),
    (INF, 0.05, 1.6),
    (4.313, 0.576, None),  # 5
    (162.056, 1.08, 1.69),
    (-3.294, 0.408, None),
    (-1.46, 0.6, 1.59),
    (11.839, 0.3, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9158095B2/example-5")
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
