"""Miniature camera lens, 8 elements, f/1.596. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0633, 0.0433, -0.1029, 0.2763, -0.4432, 0.4446, -0.28, 0.1065, -0.0224, 0.002),
    2: (5.7198, -0.0446, 0.0892, -0.2735, 0.5366, -0.6849, 0.5629, -0.2886, 0.084, -0.0106),
    3: (-4.7433, -0.0954, 0.3142, -1.2053, 3.1368, -5.0428, 5.0474, -3.0623, 1.0313, -0.1479),
    4: (-6.8939, -0.0489, 0.0707, 0.042, -0.6661, 2.0606, -3.2101, 2.7869, -1.2842, 0.2464),
    5: (-9.545, -0.084, 0.4445, -2.3444, 6.5487, -11.2592, 12.027, -7.761, 2.7681, -0.4176),
    6: (-8.1202, -0.0609, -0.0304, 0.1542, -0.5663, 0.9636, -0.9982, 0.6448, -0.232, 0.0344),
    7: (8.393, -0.282, 0.6104, -2.0586, 4.442, -6.1262, 5.3184, -2.7949, 0.8116, -0.1003),
    8: (-16.9723, -0.208, 0.3147, -0.8767, 1.6222, -1.9279, 1.4724, -0.6933, 0.1816, -0.02),
    9: (-27.606, -0.0707, 0.2362, -0.5507, 0.6652, -0.4825, 0.2246, -0.0676, 0.012, -0.001),
    10: (-1.2807, 0.1478, -0.2466, 0.2136, -0.1292, 0.0622, -0.0209, 0.0042, -0.0005, 0.0),
    11: (-3.6588, 0.1163, -0.2758, 0.2744, -0.1767, 0.0706, -0.0171, 0.0024, -0.0002, 0.0),
    12: (1.5936, -0.0208, 0.0436, -0.0355, 0.0134, -0.0028, 0.0003, 0.0, 0.0, 0.0),
    13: (-4.2761, 0.0942, -0.1361, 0.0794, -0.0254, 0.0049, -0.0006, 0.0, 0.0, 0.0),
    14: (-43.4471, 0.2139, -0.3417, 0.2495, -0.1017, 0.0248, -0.0037, 0.0003, 0.0, 0.0),
    15: (-99.0, -0.1257, -0.0364, 0.1176, -0.0688, 0.02, -0.0033, 0.0003, 0.0, 0.0),
    16: (-1.3165, -0.2595, 0.1617, -0.0644, 0.0168, -0.0029, 0.0003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.871, 0.778, 1.546),  # 1
    (9.08, 0.142, None),
    (14.426, 0.23, 1.677),
    (4.308, 0.246, None),
    (5.887, 0.396, 1.546),  # 5
    (11.468, 0.197, None),
    (7.406, 0.256, 1.677),
    (6.67, 0.318, None),
    (-6.091, 0.567, 1.546),
    (-1.673, 0.025, None),  # 10
    (-29.144, 0.3, 1.546),
    (-8.272, 0.025, None),
    (-7.714, 0.35, 1.546),
    (-7.228, 0.264, None),
    (-6.33, 0.3, 1.546),  # 15
    (1.858, 0.153, None),
    (INF, 0.21, 1.518),
    (INF, 0.64, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11340424B2/example-7")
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
