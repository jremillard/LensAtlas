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
EPD = 0.084  # no value depends on it
DISTANCE = 400.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.8383, 2.1438, -10.7091, 110.5179, -405.4218),
    3: (1.6852, 1.1168, -8.4046, 130.3444, -322.2342),
    4: (-6.214, -0.7992, -3.9445, 24.3002, -57.772),
    5: (-4.2374, -0.3639, -1.7585, 4.6444, -5.0542),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.04, None),  # 1
    (0.61, 0.39, 1.53),
    (1.16, 0.46, None),
    (2.34, 0.4, 1.58),
    (3.98, 0.06, None),  # 5
    (INF, 0.21, 1.52),
    (INF, 0.05, None),
    (INF, 0.4, 1.52),
    (INF, 0.08, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8270099B2/embodiment-1")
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
