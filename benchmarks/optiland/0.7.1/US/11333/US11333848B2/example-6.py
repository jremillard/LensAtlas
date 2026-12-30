"""Miniature camera lens, 4 elements, 3.66 mm, f/2.28. Optiland 0.7.1.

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
    2: (-0.12082, -0.0063568, 0.019451, -0.029149, -0.095615, 0.14288, -0.045464, -0.076204),
    3: (78.465, -0.050949, -0.0016001, -0.93645, 1.9573, -1.8095, 0.63756, 0.049656),
    4: (25.602, 0.081926, -0.013533, -0.72169, 1.4126, -0.88551, -0.21335, 0.47073),
    5: (-70.75, 0.16711, 0.093835, -0.54193, 1.5461, -1.99, 1.0878, 0.022125),
    6: (4.3352, -0.0042282, -0.083668, 0.14161, -0.03219, -0.097599, 0.12699, -0.017275),
    7: (-0.47909, -0.0037054, -0.0068611, 0.017063, -0.026626, 0.024413, -0.0070053, 0.00048607),
    8: (-171.69, -0.3303, 0.20147, -0.066771, 0.013536, -0.0015456, 8.084e-05, -8.3555e-07),
    9: (-8.4659, -0.1464, 0.072826, -0.024643, 0.005215, -0.00063951, 3.4039e-05, 8.3461e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.232, None),  # 1
    (1.395, 0.714, 1.54),
    (11.958, 0.08, None),
    (-9.218, 0.271, 1.66),
    (18.27, 0.48, None),  # 5
    (-2.111, 0.786, 1.54),
    (-1.279, 0.616, None),
    (3.69, 0.32, 1.54),
    (1.126, 0.396, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.427, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333848B2/example-6")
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
