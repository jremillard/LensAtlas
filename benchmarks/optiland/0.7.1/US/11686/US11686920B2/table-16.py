"""Miniature camera lens, 6 elements, 3.2 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.1e-05, -3.2e-05, 0.0),
    2: (-0.070237, -0.001152, -0.00015, 0.0),
    3: (-1.91777, 0.001147, -0.000301, 0.000675),
    4: (0.92986, 0.004549, -0.00026, 0.000653),
    8: (-54.81723, 0.002066, 0.000217, -2e-05),
    9: (22.549235, -0.027599, 0.002957, -0.000119),
    10: (6.951181, -0.01325, 0.000595, 0.0),
    11: (-25.81716, -0.001702, 0.001055, -4.5e-05),
    12: (-8.669333, -0.007171, 0.001496, -6.6e-05),
    13: (-52.60729, -0.003063, 0.000116, 2e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-89.277, 0.553, 1.5348),  # 1
    (1.889, 1.586, None),
    (7.517, 0.6, 1.6612),
    (17.903, 0.43, None),
    (INF, 0.129, None),  # 5
    (-50.109, 2.013, 1.755),
    (-3.995, 0.336, None),
    (10.285, 1.382, 1.5348),
    (-17.065, 0.105, None),
    (-12.604, 0.496, 1.6612),  # 10
    (4.469, 0.2, None),
    (2.968, 1.519, 1.5348),
    (-9.847, 0.5, None),
    (INF, 0.4, 1.5168),
    (INF, 3.2, None),  # 15
    (INF, 0.4, 1.5168),
    (INF, 0.17, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11686920B2/table-16")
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
