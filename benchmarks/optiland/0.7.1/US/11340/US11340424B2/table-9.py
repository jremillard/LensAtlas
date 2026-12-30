"""Miniature camera lens, 8 elements, 4.493 mm, f/1.769. Optiland 0.7.1.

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
    1: (-1.0516, 0.0478, -0.14, 0.4507, -0.8658, 1.0508, -0.8128, 0.388, -0.1047, 0.0122),
    2: (2.6211, -0.052, 0.1658, -0.6445, 1.5661, -2.4077, 2.3313, -1.3811, 0.4571, -0.0648),
    3: (-4.7433, -0.1204, 0.4379, -1.6735, 4.4706, -7.5899, 8.1491, -5.3562, 1.9677, -0.3093),
    4: (-6.892, -0.0498, 0.0136, 0.2601, -0.9246, 1.8448, -2.2435, 1.6637, -0.6932, 0.1268),
    5: (-10.0, -0.0608, 0.1863, -1.0842, 3.1311, -5.6676, 6.4248, -4.4193, 1.6834, -0.2706),
    6: (-8.1202, -0.0944, 0.1696, -0.6334, 1.4474, -2.271, 2.2665, -1.3639, 0.453, -0.0643),
    7: (6.4576, -0.2676, 0.4809, -1.665, 3.8679, -5.7764, 5.4152, -3.067, 0.9586, -0.1272),
    8: (-15.231, -0.1905, 0.207, -0.5437, 1.0278, -1.2629, 0.9947, -0.4787, 0.1269, -0.0141),
    9: (-27.606, -0.0567, 0.1518, -0.3511, 0.4196, -0.313, 0.1569, -0.0524, 0.0103, -0.0009),
    10: (-1.3479, 0.1276, -0.1941, 0.1568, -0.0889, 0.0411, -0.0134, 0.0026, -0.0003, 0.0),
    11: (-3.6588, 0.1046, -0.2429, 0.2096, -0.1205, 0.0453, -0.0106, 0.0015, -0.0001, 0.0),
    12: (3.1984, -0.003, 0.0064, -0.0062, 0.0019, -0.0002, 0.0, 0.0, 0.0, 0.0),
    13: (-3.2267, 0.0612, -0.0916, 0.0561, -0.0193, 0.004, -0.0005, 0.0, 0.0, 0.0),
    14: (-42.9141, 0.183, -0.2749, 0.1909, -0.0746, 0.0175, -0.0025, 0.0002, 0.0, 0.0),
    15: (-99.0, -0.0865, -0.0455, 0.099, -0.0543, 0.0152, -0.0025, 0.0002, 0.0, 0.0),
    16: (-1.2931, -0.2251, 0.1293, -0.0489, 0.0122, -0.0021, 0.0002, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.822, 0.728, 1.546),  # 1
    (9.061, 0.166, None),
    (20.107, 0.23, 1.677),
    (4.716, 0.243, None),
    (7.071, 0.479, 1.546),  # 5
    (13.072, 0.166, None),
    (6.501, 0.263, 1.677),
    (6.594, 0.36, None),
    (-5.853, 0.602, 1.546),
    (-1.638, 0.025, None),  # 10
    (-11.696, 0.3, 1.546),
    (-9.024, 0.032, None),
    (-8.191, 0.35, 1.546),
    (-7.711, 0.236, None),
    (-5.715, 0.3, 1.546),  # 15
    (1.96, 0.155, None),
    (INF, 0.21, 1.518),
    (INF, 0.64, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11340424B2/table-9")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
