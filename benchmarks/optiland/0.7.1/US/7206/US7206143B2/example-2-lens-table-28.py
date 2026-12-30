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
    4: (4.6395, -0.030854, 0.053138, -0.026513, 0.0090609),
    5: (-62.6728, 0.018267, -0.017899, 0.0031652, 0.0),
    6: (771.1171, 0.057657, -0.030982, 0.0066834, 0.0),
    7: (-1.0467, 0.022897, -0.0047964, 0.0029245, 0.00016877),
    8: (-2.821, -0.021878, -0.0029258, 0.0011735, -7.1091e-05),
    9: (-2.5376, -0.036646, 0.00501, -0.00065295, 5.2524e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (3.0843, 0.8564, 1.60311),
    (-10.6426, 0.3922, None),
    (-3.3263, 0.6, 1.57268),
    (4.6349, 0.2, None),  # 5
    (-46.2321, 1.0375, 1.50913),
    (-2.2089, 0.2, None),
    (1.7661, 0.8, 1.50913),
    (1.5032, 1.5351, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.5287, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-2-lens-table-28")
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
