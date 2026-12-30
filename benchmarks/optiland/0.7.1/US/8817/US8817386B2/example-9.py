"""Miniature camera lens, 4 elements, 3.92 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-5.6619, 0.299792, -0.162817, 0.0138292, 0.528288, -0.380836, -0.743751, 1.05267),
    3: (-1.0, -0.0307069, 0.0875504, -0.249149, 1.75943, -3.84125, 2.61469, 0.240961),
    4: (0.0, -0.0704884, 0.189658, 0.287419, -2.33998, 4.63466, -4.67893, 1.72248),
    5: (-5.17043, 0.0741528, 0.0962061, 0.246065, -0.676126, 0.930864, -1.89636, 1.80451),
    6: (-2.79014, -0.160019, 0.046218, -0.143526, 0.353564, -0.462743, 0.532154, -0.596408),
    7: (-1.3812, -0.143048, 0.150033, -0.43561, 0.578055, -0.313413, 0.0164137, 0.0152028),
    8: (0.960408, -0.195562, 0.0520356, -0.0263385, 0.0125973, 0.00254031, -0.00369422, 0.0),
    9: (-0.660496, -0.153942, 0.0537565, -0.0213895, 0.00587288, -0.000894222, 4.45568e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.229, None),  # 1
    (1.33478, 0.475, 1.544),
    (8.5272, 0.12, None),
    (42.6803, 0.255, 1.65),
    (3.7028, 0.461, None),  # 5
    (-2.30552, 0.603, 1.544),
    (-1.41443, 0.797, None),
    (-22.9885, 0.71, 1.544),
    (2.55453, 0.5, None),
    (INF, 0.3, 1.516),  # 10
    (INF, 0.305, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/example-9")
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
