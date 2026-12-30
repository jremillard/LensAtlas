"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00033473, 0.0055328, 0.0011133, 0.0),
    4: (4.6682, -0.018046, 0.059706, -0.023485, 0.0088554),
    5: (-88.8288, 0.023469, -0.015225, 0.003898, 0.0),
    6: (192.4597, 0.058402, -0.028706, 0.0068722, 0.0),
    7: (-0.8885, 0.021238, -0.0039995, 0.0028581, 0.00011619),
    8: (-2.9206, -0.021761, -0.0033999, 0.0012756, -7.8141e-05),
    9: (-2.3084, -0.039894, 0.0053319, -0.00068344, 5.1655e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.9914, 0.8699, 1.60311),
    (-9.5883, 0.3684, None),
    (-3.2245, 0.6, 1.57268),
    (5.3819, 0.2148, None),  # 5
    (-24.3563, 1.0248, 1.50913),
    (-2.4488, 0.2, None),
    (1.8353, 0.852, 1.50913),
    (1.6319, 1.5351, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.4315, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-3-lens-table-25")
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
