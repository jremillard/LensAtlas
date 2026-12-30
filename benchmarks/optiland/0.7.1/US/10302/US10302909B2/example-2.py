"""Miniature camera lens, 6 elements, 3.88 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.21068, 0.018456, -0.10364, 0.45838, -1.1063, 1.4314, -0.96001, 0.23708),
    4: (20.422, -0.13366, 0.33693, -1.4034, 4.3167, -7.9455, 7.5364, -2.872),
    5: (200.0, -0.18491, 0.35028, -0.29639, 0.3646, -1.1263, 1.7259, -0.90811),
    6: (-23.869, -0.01102, 0.34179, -0.95536, 3.0478, -5.9263, 6.0032, -2.2223),
    7: (-200.0, -0.16041, -0.081879, 0.11847, -0.46313, 1.1656, -1.8689, 1.3601),
    8: (9.2746, -0.084559, 0.050537, -0.48834, 1.2425, -1.534, 0.94117, -0.19481),
    9: (-3.8492, 0.05362, -0.3181, 0.55834, -0.29473, -0.061125, 0.11268, -0.032276),
    10: (-0.8186, 0.066518, -0.070297, 0.12388, -0.03602, -0.010475, 0.003837, 4.5103e-06),
    11: (-10.326, -0.08575, -0.064731, 0.091308, -0.068868, 0.021713, -0.0013723, -0.00025691),
    12: (-9.6924, 0.0065469, -0.19336, 0.19941, -0.13123, 0.051045, -0.01027, 0.00082612),
    13: (-0.038076, 0.10197, -0.22577, 0.16223, -0.05469, 0.0099586, -0.00095227, 3.7854e-05),
    14: (-82970.0, 0.029142, -0.1173, 0.084428, -0.029048, 0.0052327, -0.00047375, 1.7039e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.327, None),  # 1
    (INF, -0.327, None),
    (1.423, 0.629, 1.544),
    (8.844, 0.105, None),
    (13.342, 0.24, 1.651),  # 5
    (3.191, 0.321, None),
    (76.456, 0.375, 1.544),
    (-4.704, 0.34, None),
    (-0.935, 0.3, 1.651),
    (-1.29, 0.054, None),  # 10
    (1.598, 0.505, 1.544),
    (3.532, 0.397, None),
    (-2.441, 0.351, 1.535),
    (-44.788, 0.35, None),
    (INF, 0.3, 1.517),  # 15
    (INF, 0.314, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10302909B2/example-2")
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
