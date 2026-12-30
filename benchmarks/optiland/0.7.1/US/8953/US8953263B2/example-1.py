"""Miniature camera lens, 4 elements, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.53, 0.0276, 0.0118, -0.0034, 0.00198),
    2: (1.0, 0.117, -0.0992, 0.0631, -0.019),
    3: (0.875, -0.192, -0.281, -2.03, 5.97),
    4: (-1.0, -0.352, 0.0251, -1.36, 0.24),
    5: (-0.875, -0.177, 0.00835, -0.0247, -0.425),
    6: (-0.767, 0.128, -0.0452, -0.0763, 0.06),
    7: (-1.0, 0.676, -0.858, 0.41, -0.0223),
    8: (-1.0, 0.03, -0.0682, 0.0183, -0.00217),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.568, 0.802, 1.531),  # 1
    (24.305, 0.488, None),
    (40.0, 0.532, 1.531),
    (-3.047, 0.238, None),
    (-20.623, 0.759, 1.851),  # 5
    (-0.95, 0.281, None),
    (-0.553, 0.4, 1.585),
    (59822.7, 0.2, None),
    (INF, 0.1, 1.517),
    (INF, 0.2, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8953263B2/example-1")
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
