"""Miniature camera lens, 2 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.083  # no value depends on it
DISTANCE = 400.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4.264, 2.5635, -5.1029, 21.1922, -24.4866),
    3: (2.4026, 1.4113, -16.8679, 212.7956, -590.2169),
    4: (-126.0165, -0.37, -5.5929, 30.2835, -78.7899),
    5: (0.6002, -0.7671, 0.0838, 0.9008, -2.6597),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.04, None),  # 1
    (0.6, 0.39, 1.53),
    (1.19, 0.48, None),
    (2.3, 0.4, 1.58),
    (3.1, 0.06, None),  # 5
    (INF, 0.21, 1.52),
    (INF, 0.05, None),
    (INF, 0.4, 1.52),
    (INF, 0.08, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270099B2/embodiment-2")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
