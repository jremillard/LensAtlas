"""Miniature camera lens, 3 elements, 5.013 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (25.8408, -0.0684156, -0.0621333, 0.0107211, -0.0907655, 0.0135421, 0.117743, -0.168189),
    3: (1.33811, -0.0270276, -0.0135115, -0.00919301, 0.0144867, -0.00170906, -0.00642628, 0.00230094),
    4: (-0.870576, 0.131794, -0.0489178, -0.0457772, 0.171945, -0.190392, 0.0995169, -0.0201315),
    5: (3.44373, 0.0175876, 0.0153343, 0.0102894, -0.00670791, -0.000217982, 0.000916302, -0.000174721),
    6: (-8.44035, -0.00694865, 0.00029841, 0.000278163, -6.31408e-05, 4.89103e-06, -9.36535e-08, -2.19446e-08),
    7: (-3.42779, -0.0179099, 0.0023641, -0.000519999, 5.68945e-05, -2.98338e-06, 1.42863e-07, -1.05161e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.35, None),  # 1
    (4.89911, 1.152, 1.60602),
    (-2.08542, 0.6618, None),
    (-0.95475, 0.987, 1.58387),
    (-4.51679, 0.3675, None),  # 5
    (2.23064, 2.1594, 1.53116),
    (6.60981, 0.3, None),
    (INF, 0.43, 1.51633),
    (INF, 1.004804, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7532416B2/example-1")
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
