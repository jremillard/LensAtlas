"""Telephoto lens, 6 elements, 15.31 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 3.86653

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0918, -0.00041323, -0.000271, 0.0002667, -0.00016, 6.17e-05, -1.6e-05, 2.61e-06, -2.5e-07, 1.02e-08),
    3: (51.5057, 0.0011404, -0.007596, 0.010963, -0.007172, 0.002151, -0.0001, -0.0001, 2.42e-05, -1.6899e-06),
    4: (-75.8567, 0.010515, -0.030519, 0.031818, -0.002954, -0.01933, 0.016263, -0.00593, 0.001049, -7.3231e-05),
    5: (99.0, -0.00043841, -0.00046, -0.010793, 0.055031, -0.08081, 0.057089, -0.02147, 0.004143, -0.00032333),
    6: (0.0068, 0.0041686, 0.072879, -0.12612, 0.13147, -0.09728, 0.05049, -0.01688, 0.003186, -0.00025457),
    7: (-0.6947, 0.0024412, 0.091524, -0.15456, 0.16522, -0.13404, 0.080566, -0.03174, 0.007027, -0.00065327),
    8: (0.1422, -0.023197, 0.041848, -0.065628, 0.099917, -0.11501, 0.083203, -0.03484, 0.007702, -0.00069539),
    9: (-0.1116, -0.013987, 0.0041661, -0.017082, 0.041531, -0.05327, 0.038803, -0.01604, 0.003501, -0.00031272),
    10: (-99.0, -0.0025386, -0.007371, 0.0040862, -0.00769, 0.006812, -0.00346, 0.001055, -0.00019, 1.6165e-05),
    11: (6.0143, -0.010509, 0.0048068, -0.00723, -0.001463, 0.005061, -0.0032, 0.000989, -0.00016, 1.0823e-05),
    12: (-1.89, -0.13715, 0.077966, -0.037639, 0.0029634, 0.012292, -0.00966, 0.0035, -0.00064, 4.8641e-05),
    13: (-0.0453, -0.13876, 0.084386, -0.05138, 0.024317, -0.00705, 0.000626, 0.00028, -9.3e-05, 8.7194e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.077, 0.6216, 1.55),  # 1
    (INF, 1.6784, 1.55),  # 2: stop
    (41.9338, 0.3272, None),
    (15.8489, 0.35, 1.55),
    (273.3886, 0.08, None),  # 5
    (-16.698, 0.2072, 1.65),
    (6.0444, 0.0965, None),
    (3.8565, 0.4494, 1.55),
    (4.8225, 2.566, None),
    (1000.0, 0.4188, 1.67),  # 10
    (-9.1309, 0.33, None),
    (6.6655, 0.28, 1.55),
    (2.9003, 2.7931, None),
    (INF, 0.2, 1.52),
    (INF, 3.1817, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11656436B2/table-9")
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
lens = build(ROWS, angle=10.04)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
