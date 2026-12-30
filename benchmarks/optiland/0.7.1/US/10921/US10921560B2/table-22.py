"""Wide-angle lens, 5 elements, 3.01 mm. Optiland 0.7.1.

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
    1: (0.5058, -0.033545, 0.66529, -6.5404, 38.721, -143.0, 332.17, -472.24, 375.55, -128.42),
    2: (-67.3095, 0.19803, -0.51344, 1.0177, 1.2197, -23.197, 89.325, -172.95, 168.45, -66.191),
    3: (37.0012, -0.20563, -0.17914, -1.1521, 21.717, -138.71, 452.58, -826.32, 799.94, -322.74),
    4: (-98.8285, 0.057313, -2.4396, 12.964, -40.159, 78.451, -96.254, 71.626, -29.507, 5.1923),
    5: (14.7131, 0.19586, -2.6403, 11.828, -32.167, 56.115, -62.101, 42.085, -15.941, 2.5874),
    6: (0.6293, 0.054494, -0.52604, 0.18217, 0.9832, -1.643, 1.0519, -0.24146, 0.0, 0.0),
    7: (9.3619, 0.16378, -0.24127, -1.0351, 2.9261, -3.1476, 1.7749, -0.52869, 0.067257, -0.00051452),
    8: (-3.9063, 0.0080324, 0.12328, -0.7727, 1.3664, -1.1141, 0.49791, -0.12718, 0.01758, -0.001029),
    9: (-0.0701, 0.24903, -0.96102, 1.7356, -1.8135, 1.1681, -0.46467, 0.11132, -0.014769, 0.00083754),
    10: (-2.5407, -0.29569, 0.2681, -0.16853, 0.073235, -0.022284, 0.0046829, -0.00064647, 5.2442e-05, -1.8807e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.404, 0.4343, 1.55),  # 1
    (3.5658, 0.3748, None),
    (-5.6609, 0.24, 1.67),
    (13.2106, 0.0453, None),
    (13.1321, 0.7111, 1.55),  # 5
    (-2.5894, 0.1899, None),
    (-4.5735, 0.4722, 1.55),
    (-0.9578, 0.3683, None),
    (-1.814, 0.3609, 1.55),
    (1.391, 0.3888, None),  # 10
    (INF, 0.11, 1.52),
    (INF, 0.3543, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10921560B2/table-22")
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
