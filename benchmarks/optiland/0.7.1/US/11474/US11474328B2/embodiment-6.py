"""Miniature camera lens, 6 elements, 4.829 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.75816, 0.014747, 0.013843, -0.014776, 0.014633, -0.0098926, 0.0048288, -0.0013112),
    3: (48.601, -0.16029, 0.23113, -0.029248, -0.31956, 0.39259, -0.19581, 0.036508),
    4: (98.781, -0.16982, 0.34928, -0.29868, 0.056396, 0.083453, -0.05367, 0.0089019),
    5: (-19.635, 0.0079038, 0.12676, -0.16303, 0.084158, 0.02349, -0.045616, 0.016064),
    6: (58.15, -0.15, 0.27703, -0.83732, 1.4937, -1.6709, 1.0171, -0.25038),
    7: (86.08, -0.18363, 0.32124, -0.65848, 0.88239, -0.75941, 0.37346, -0.073753),
    8: (-32.119, -0.19109, 0.12809, 0.001837, -0.11913, 0.10679, -0.036728, 0.0044574),
    9: (-9.7956, -0.16379, 0.047665, 0.017769, -0.036343, 0.017891, -0.0031912, 0.00014244),
    10: (14.299, -0.036053, -0.03386, 0.015855, -0.0018183, -0.0026521, 0.0012276, -0.00014528),
    11: (-2.5794, 0.021573, -0.022589, 0.0042143, 0.0019148, -0.00083801, 0.00011365, -5.3819e-06),
    12: (-0.66588, 0.017486, -0.0026498, 0.0035924, -0.0010074, 0.00013965, -1.0067e-05, 3.0889e-07),
    13: (-92.216, -0.03722, 0.014563, -0.0045938, 0.00089, -0.00010658, 7.1553e-06, -2.001e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.569, None),  # 1
    (1.758, 0.92, 1.54),
    (9.67, 0.03, None),
    (12.187, 0.252, 1.66),
    (3.958, 0.366, None),  # 5
    (101.061, 0.223, 1.66),
    (27.286, 0.236, None),
    (9.91, 0.43, 1.54),
    (6.62, 0.369, None),
    (13.14, 0.518, 1.54),  # 10
    (-2.32, 0.837, None),
    (-1.805, 0.369, 1.54),
    (11.642, 0.308, None),
    (INF, 0.11, 1.52),
    (INF, 0.416, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11474328B2/embodiment-6")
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
