"""Miniature camera lens, 7 elements, 0.97 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.8741, 0.0012826, 7.3034e-07, -8.1294e-07, 8.113e-07, -3.1954e-08),
    2: (-0.7679, -0.023134, 0.015975, -0.0093149, 0.0037093, 1.9472e-05),
    3: (0.5053, -0.016514, 0.0051182, -0.0050195, -0.0034533, 0.0),
    4: (2.2997, 0.030588, -0.0016418, 0.0058917, -0.012445, 0.0),
    5: (18.4808, -0.018137, -0.00069177, -0.006602, 0.0061738, 0.0),
    6: (28.9475, 0.0079615, 0.011855, 0.010128, 0.0095601, 0.0),
    8: (0.4975, -0.016064, -0.014605, 0.0, 0.0, 0.0),
    9: (7.4179, -0.05074, 0.016488, -0.010927, 0.022712, 0.0),
    10: (-46.4407, -0.16294, -0.022531, -0.066031, 0.077772, 0.0),
    11: (-8.5503, -0.017955, 0.073796, -0.0047271, -0.018364, 0.0),
    12: (-12.2639, 0.01678, 0.030114, -0.010226, -0.036412, 0.0),
    13: (-2.1012, -0.054394, -0.048087, 0.011225, -0.0049931, 0.0),
    14: (0.1919, -0.1287, -0.025242, 0.015765, 0.035424, 0.0),
    15: (0.0, -0.14385, 0.0028408, 0.011402, -0.00060616, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.5918, 0.25, 1.54),  # 1
    (0.9444, 0.7437, None),
    (1.8772, 0.3026, 1.55),
    (2.3699, 0.6262, None),
    (-5.9421, 1.535, 1.67),  # 5
    (-6.5596, 0.7481, None),
    (INF, -0.1185, None),
    (1.617, 0.4352, 1.55),
    (-4.6912, 0.2695, None),
    (3.0982, 0.26, 1.67),  # 10
    (1.1592, 0.044, None),
    (1.4184, 0.9888, 1.54),
    (-1.3123, 0.3507, None),
    (-1.8297, 0.25, 1.67),
    (24.6668, 0.8147, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11067777B2/table-29")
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
