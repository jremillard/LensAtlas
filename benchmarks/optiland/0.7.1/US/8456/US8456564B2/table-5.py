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
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3005, -0.04475, -0.3002, 1.436, -3.595, -6.826, 39.01, -27.66, -35.58, -11.25),
    4: (30.7, -0.1044, -0.4187, 0.5266, 1.994, -20.4, -25.53, 179.8, -30.19, -327.1),
    5: (-1802.0, -0.6085, 1.068, -6.408, 1.854, 31.56, -68.53, -29.28, -78.29, -239.5),
    8: (-1000.0, 0.05002, -0.04435, 0.01406, -0.01776, 0.0002029, 0.01411, 0.0001418, -0.008195, 0.002898),
    9: (0.3736, 0.1028, 0.036, -0.0161, -0.0008223, 0.001527, 8.519e-05, 0.0, 0.0, 0.0),
    12: (-100000000000.0, 0.1606, -0.2456, 0.1465, -0.02586, -0.005853, 0.000895, 0.000444, 5.743e-05, -3.681e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.032, 0.33, 1.507),  # 1
    (INF, 0.492, 1.591),
    (INF, 0.085, 1.574),
    (7.358, 0.285, None),
    (-9.077, 0.25, 1.574),  # 5
    (INF, 0.65, 1.591),
    (INF, 0.25, 1.574),
    (-119.059, 0.448, None),
    (-1.884, 0.05, 1.574),
    (INF, 0.3, 1.591),  # 10
    (INF, 0.1, 1.574),
    (4.406, 0.049, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8456564B2/table-5")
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
