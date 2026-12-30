"""Wide-angle lens, 5 elements, 0.93 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.047  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.003904487, -0.01681899, 0.007896167, -0.001638335, 0.0001647444, -6.491633e-06),
    4: (-10.8, 0.2398638, -0.09918802, 0.01209868, 0.0, 0.0, 0.0),
    5: (0.0, 0.1152417, 0.00381448, -0.01533138, 0.002884126, -2e-16, 0.0),
    6: (0.0, 0.1023612, -0.02278481, 0.02887793, 0.0, 0.0, 0.0),
    10: (0.0, -0.04978045, -0.1158165, 0.1138644, -0.08197834, 0.0, 0.0),
    11: (0.0, -0.002296058, -0.03377176, 0.01310583, -0.00725748, 0.001537473, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.0636, 1.0, 1.744),  # 1
    (2.8886, 2.994, None),
    (28.0, 0.5, 1.535),
    (1.8, 0.2879, None),
    (7.6453, 2.0459, 1.661),  # 5
    (33.4017, 1.0738, None),
    (INF, 0.3474, None),
    (2.0938, 1.6995, 1.553),
    (-1.7925, 0.05, None),
    (-232.6656, 0.7814, 1.661),  # 10
    (31.0419, 0.3308, None),
    (INF, 0.61, 1.517),
    (INF, 1.2473, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10656378B2/example-2")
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
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
