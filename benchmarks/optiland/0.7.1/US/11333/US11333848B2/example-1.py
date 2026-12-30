"""Miniature camera lens, 4 elements, 3.64 mm, f/2.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.092179, -0.0029901, 0.017813, -0.018582, -0.084551, 0.13257, -0.10413, -0.042071),
    3: (111.32, -0.048797, 0.012762, -0.99384, 1.9751, -1.6611, 0.42224, 0.10812),
    4: (39.02, 0.078836, -0.019926, -0.69159, 1.3824, -0.9816, 0.12117, 0.1978),
    5: (-134.47, 0.16171, 0.095528, -0.49759, 1.5375, -2.0471, 1.2366, -0.047843),
    6: (4.8225, -0.007805, -0.075917, 0.15086, -0.019908, -0.1047, 0.08432, 0.026935),
    7: (-0.53176, -0.00012337, -0.0014999, 0.02367, -0.027448, 0.026314, -0.0065682, -0.0002925),
    8: (-154.0, -0.33399, 0.20268, -0.066661, 0.01351, -0.0015599, 8.015e-05, -3.838e-07),
    9: (-8.0589, -0.14821, 0.073743, -0.024931, 0.0052292, -0.00063153, 3.3436e-05, -8.222e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.24, None),  # 1
    (1.371, 0.662, 1.54),
    (12.883, 0.065, None),
    (-9.972, 0.241, 1.66),
    (14.01, 0.483, None),  # 5
    (-2.344, 0.89, 1.54),
    (-1.346, 0.559, None),
    (3.57, 0.357, 1.54),
    (1.095, 0.404, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.435, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333848B2/example-1")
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
