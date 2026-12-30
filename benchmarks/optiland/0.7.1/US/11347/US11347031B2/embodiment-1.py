"""Miniature camera lens, 6 elements, 4.623 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.92625

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (3.0474, 0.088532, 0.0091938, -0.011395, 0.026568, -0.026829, 0.014094, -0.0027607, 0.0, 0.0),
    3: (0.0, 0.16951, -0.043903, 0.053448, 0.0037493, -0.047189, 0.044138, -0.011097, 0.0, 0.0),
    5: (0.0, 0.015153, -0.01806, 0.01923, -0.0043094, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -0.1607, 0.069405, -0.070698, 0.044014, -0.005503, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.1227, -0.076782, 0.10444, -0.21527, 0.24903, -0.10086, 0.0, 0.0, 0.0),
    8: (0.0, -0.092973, -0.17251, 0.28522, -0.24897, 0.12485, -0.031807, 0.0, 0.0, 0.0),
    9: (0.0, 0.13511, -0.24442, 0.52731, -0.51049, 0.17455, 0.021752, -0.014103, 0.0, 0.0),
    10: (0.0, -0.12133, -0.15217, 0.48546, -0.50759, 0.21134, -0.015932, -0.0058127, 0.0, 0.0),
    11: (0.0, -0.19193, 0.037883, -0.33894, 0.8815, -0.91664, 0.4453, -0.083322, 0.0, 0.0),
    12: (0.0, 0.055037, 0.02855, -0.36603, 0.67199, -0.52295, 0.19682, -0.029479, 0.0, 0.0),
    13: (0.0, -0.032811, -0.04755, 0.063089, -0.04272, 0.019111, -0.005592, 0.0010065, -9.9725e-05, 4.1353e-06),
    14: (0.0, -0.023631, -0.046156, 0.04498, -0.023687, 0.0078975, -0.0016908, 0.00022484, -1.6957e-05, 5.5732e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.749, None),  # 1
    (-15.227, 0.31, 1.5439),
    (-5.143, 0.439, None),
    (INF, -0.237, None),  # 4: stop
    (1.964, 0.423, 1.5352),  # 5
    (2.472, 0.313, None),
    (9.766, 0.477, 1.5439),
    (-3.529, 0.166, None),
    (-1.336, 0.434, 1.6713),
    (-6.372, 0.063, None),  # 10
    (5.418, 0.3, 1.615),
    (-3.054, 2.004, None),
    (-4.02, 0.3, 1.5439),
    (8.418, 0.047, None),
    (INF, 0.11, 1.5168),  # 15
    (INF, 0.69, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11347031B2/embodiment-1")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=34.455)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
