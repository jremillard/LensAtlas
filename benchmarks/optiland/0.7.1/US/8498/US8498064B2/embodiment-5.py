"""Camera lens, 4 elements, 4.3 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    2: (-11.2, 0.0, 0.212, 0.0, -0.24, 0.0, 0.201, 0.0, -0.0834, 0.0),
    3: (9.49, 0.0, 0.0359, 0.0, -0.0942, 0.0, 0.109, 0.0, -0.0457, 0.0),
    4: (0.0, 0.0128, 0.0224, 0.000424, -0.0392, -0.0189, 0.0796, 0.0253, -0.0405, 0.0),
    5: (1.36, 0.00498, 0.0259, 0.0135, -0.00745, -0.00117, 0.0202, -0.0225, 0.0236, 0.0),
    6: (2.33, -0.0341, 0.0886, -0.11, 0.0151, -0.00328, 0.0203, 0.00151, -0.00852, 0.0),
    7: (-2.82, -0.117, 0.00698, 0.105, -0.112, 0.0268, -0.00342, 0.0124, 0.00285, -0.00432),
    8: (-10.0, -0.125, -0.174, 0.0993, 0.00863, 0.0043, -0.0034, -0.00181, -9.12e-05, 0.000233),
    9: (-3.88, -0.0253, -0.178, 0.148, -0.0354, -0.00547, 0.00188, 0.000817, -0.000244, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.171, None),  # 1
    (1.829, 0.767, 1.535),
    (-7.518, 0.03, None),
    (-38.943, 0.501, 1.635),
    (3.362, 0.817, None),  # 5
    (-5.65, 0.865, 1.535),
    (-1.983, 0.22, None),
    (3.026, 0.7, 1.535),
    (1.184, 0.35, None),
    (INF, 0.15, 1.518),  # 10
    (INF, 0.7, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498064B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
