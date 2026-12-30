"""Zoom lens, embodiment 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (8.7178, 8.6421, 6.521),
    2: (1.5, 1.1785, 35.865),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-41.7255750051, 0.0002149272994696, -2.477580347496e-06, 3.917726083874e-08, -2.825440769875e-10),
    15: (0.0, -8.013642300737e-06, -9.849692443143e-08, -4.016660534087e-10, -1.653245428305e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-472.291, 1.76, 1.702),  # 1
        (24.341, 3.6, None),
        (33.837, 2.52, 1.84666),
        (1469.995, d4, None),
        (INF, 2.67, None),  # 5
        (22.527, 4.5, 1.58913),
        (-13.461, 3.53, 1.81474),
        (32.067, 0.85, None),
        (-47.523, 1.11, 1.80518),
        (-140.9, 0.29, None),  # 10
        (-53.073, 1.77, 1.713),
        (-19.074, 0.1, None),
        (106.317, 3.0, 1.84666),
        (38.45, 5.0, 1.744),
        (-18.784, d15, None),  # 15
        (-64.742, 2.91, 1.84666),
        (-25.928, 0.12, None),
        (-65.354, 1.76, 1.7995),
        (58.26, 7.27, None),
        (-13.725, 1.76, 1.8042),  # 20
        (-40.624, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793534A/embodiment-2")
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
