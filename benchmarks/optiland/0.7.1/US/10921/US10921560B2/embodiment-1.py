"""Wide-angle lens, 5 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.3325, -0.058555, 0.86024, -11.997, 92.457, -435.89, 1266.4, -2213.3, 2131.3, -868.83),
    3: (-42.4702, 0.028296, -2.2745, 27.48, -200.73, 892.29, -2454.7, 4074.2, -3736.0, 1452.4),
    4: (21.1906, -0.20736, 1.0529, -8.6469, 48.4, -189.68, 481.3, -747.0, 642.77, -235.07),
    5: (24.6215, -0.1577, 0.14602, 0.67657, -4.4322, 10.498, -13.518, 10.585, -4.9644, 1.0789),
    6: (-94.8027, -0.025081, -0.70138, 3.48, -9.3165, 14.395, -12.625, 6.0002, -1.3196, 0.073809),
    7: (0.4522, 0.17448, -1.302, 2.4663, -2.8381, 2.1569, -1.013, 0.22258, 0.0, 0.0),
    8: (9.825, 0.39027, -1.6664, 3.5613, -6.6358, 10.268, -10.462, 6.34, -2.0797, 0.28471),
    9: (-3.8134, 0.086878, -0.37594, 0.68801, -1.2486, 1.8577, -1.5726, 0.7204, -0.16927, 0.016099),
    10: (-0.0426, 0.25984, -0.89731, 1.5984, -1.6883, 1.1051, -0.44707, 0.10887, -0.014664, 0.00084227),
    11: (-2.1268, -0.23623, 0.17748, -0.090375, 0.028762, -0.0055517, 0.0006345, -4.6846e-05, 3.2829e-06, -1.8006e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.0751, None),  # 1
    (2.1064, 0.3999, 1.55),
    (-327.9802, 0.3567, None),
    (-4.716, 0.24, 1.67),
    (12.095, 0.0629, None),  # 5
    (12.3975, 0.7224, 1.55),
    (-2.5649, 0.182, None),
    (-4.2325, 0.4816, 1.55),
    (-0.9969, 0.4668, None),
    (-1.8535, 0.3068, 1.55),  # 10
    (1.5773, 0.4138, None),
    (INF, 0.11, 1.52),
    (INF, 0.3793, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921560B2/embodiment-1")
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
