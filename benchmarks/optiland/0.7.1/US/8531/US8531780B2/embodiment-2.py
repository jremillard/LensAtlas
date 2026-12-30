"""Miniature camera lens, 4 elements, 4.24 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.33264, 0.00734329, -0.0064145, 1.44032e-05, 7.12716e-05, -2.93603e-06, 0.0, 0.0),
    2: (-0.945681, 0.0470719, -0.0127961, 0.00336768, -0.00192687, -0.000876364, 0.000225838, 0.0),
    3: (-0.743492, 0.0172297, 0.0101582, -0.00829258, 0.00673649, -0.00192479, 0.00024422, -3.06762e-05),
    4: (17.5147, -0.00288376, 0.0108313, 4.09024e-05, 0.00181848, -5.32333e-05, -6.53622e-05, 1.09514e-05),
    6: (-1.0, -0.235377, 0.0849848, -0.0369112, 0.013682, -0.00997343, 0.00466106, -0.000938111),
    7: (-11.5455, -0.116843, 0.0349282, 0.00260589, -0.00620284, 0.00202846, -3.64836e-05, -7.14048e-05),
    8: (-1.0, 0.0126862, -0.00639716, 0.0176737, -0.0053347, -0.000789141, 0.000649125, -9.96671e-05),
    9: (-0.612172, 0.0143653, 0.00654886, 0.00125424, 0.0055192, -0.0026266, 0.000460386, -4.91599e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.64261, 0.666, 1.544),  # 1
    (0.8686, 1.728, None),
    (2.46949, 0.849, 1.544),
    (-6.0861, 0.05, None),
    (INF, 0.733, None),  # 5
    (6.6092, 0.328, 1.65),
    (2.29033, 0.216, None),
    (-18.8929, 0.78, 1.53),
    (-1.95355, 2.5, None),
    (INF, 0.3, 1.517),  # 10
    (INF, 0.5, None),
    (INF, 0.4, 1.517),
    (INF, 0.858, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8531780B2/embodiment-2")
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
