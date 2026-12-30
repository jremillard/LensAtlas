"""Miniature camera lens, 5 elements, 4.4835 mm. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0483, 0.012631, -0.019755, 0.012597, -0.035973, 0.0),
    2: (14.112, -0.0037416, -0.0080282, -0.045471, 0.013632, 0.0),
    4: (0.0, 0.053665, 0.036551, -0.057784, 0.045325, 0.0),
    5: (9.0247, 0.020475, 0.067807, -0.07465, 0.061686, 0.0),
    6: (0.0, -0.12193, -0.022005, 0.073917, -0.062284, 0.0),
    7: (0.0, -0.056702, -0.095211, 0.073606, -0.022625, 0.0),
    8: (-121.95, 0.013333, -0.050139, -0.051072, 0.044143, -0.010953),
    9: (-65.026, 0.025074, -0.033943, 0.0079627, -0.00065855, 2.9345e-06),
    10: (-4.4012, -0.080562, 0.020923, -0.0039704, 0.00048088, -2.4947e-05),
    11: (-4.8353, -0.050673, 0.010074, -0.0016464, 0.00013496, -4.7044e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.64, 0.682, 1.534),  # 1
    (-8.234, 0.05, None),
    (INF, 0.055, None),
    (-14.096, 0.4, 1.614),
    (3.533, 0.41, None),  # 5
    (7.118, 0.4, 1.534),
    (6.161, 0.305, None),
    (-4.614, 0.887, 1.614),
    (-5.352, 0.05, None),
    (1.699, 0.661, 1.534),  # 10
    (1.375, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.714, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9442271B2/table-16")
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
