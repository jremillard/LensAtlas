"""Camera lens, 4 elements, 12.56 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.4966, -0.00098297, -0.00015476, -1.6844e-05, -4.447e-06, 0.0, 0.0),
    3: (-58.7395, -0.00019021, -0.0017851, 0.00032613, -2.1797e-05, 0.0, 0.0),
    4: (-27.6298, 0.0047316, -0.0014448, 0.00030921, -1.8214e-05, 0.0, 0.0),
    5: (-82.79, -0.0050491, 0.0086249, -0.0018486, 0.00012447, 0.0, 0.0),
    6: (-8.2283, -0.031566, 0.015451, -0.0031849, 0.00022242, 0.0, 0.0),
    7: (4.9839, -0.037551, 0.0094161, -0.001814, 0.00014342, 0.0, 0.0),
    8: (6.366, -0.052749, 0.0027826, -0.00029475, 0.00044266, -0.00024152, 3.6796e-05),
    9: (6.0631, -0.040456, 0.0022461, 0.0013818, -0.00084079, 0.00018626, -1.8002e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.6388, None),  # 1
    (4.0135, 2.084, 1.546),
    (-24.6534, 0.022, None),
    (-11.1616, 2.4443, 1.656),
    (50.073, 0.0923, None),  # 5
    (10.064, 1.01, 1.546),
    (9.7181, 1.2424, None),
    (18.969, 1.1212, 1.546),
    (5.6211, 0.6502, None),
    (INF, 0.21, 1.517),  # 10
    (INF, 3.6537, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11112579B2/table-4")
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
