"""Miniature camera lens, 3 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.7236, 0.09909, 0.05225, -0.31623, 1.03559, -1.3002, 0.68093, 0.0),
    2: (14.1687, 0.3509, -0.75112, 2.4265, -4.56561, 5.23645, -4.08605, 0.0),
    4: (10.6808, -0.22134, -2.45386, 15.53071, -21.84669, -14.48691, -0.00074, 0.0),
    5: (-0.8673, 0.2934, -0.88076, 1.44601, -1.38373, 0.01632, 0.69065, 0.0),
    6: (-8.0093, -0.59693, 0.36398, -0.05768, -0.02935, 0.05216, -0.03018, 0.00487),
    7: (-4.1062, -0.34477, 0.24809, -0.12425, 0.03489, -0.00507, 0.00134, -0.00037),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.903, 0.57, 1.56),  # 1
    (3.617, 0.254, None),
    (INF, 0.165, None),
    (-3.437, 1.247, 1.54),
    (-0.588, 0.05, None),  # 5
    (2.07, 0.433, 1.58),
    (0.638, 0.635, None),
    (INF, 0.4, 1.517),
    (INF, 0.05, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8345359B1/example-2")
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
