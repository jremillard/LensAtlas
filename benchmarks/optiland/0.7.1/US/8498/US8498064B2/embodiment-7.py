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
    2: (-11.2, 0.0, 0.196, 0.0, -0.235, 0.0, 0.19, 0.0, -0.082, 0.0),
    3: (9.49, 0.0, 0.032, 0.0, -0.0895, 0.0, 0.097, 0.0, -0.04, 0.0),
    4: (0.0, 0.0115, 0.031, -0.00119, -0.0366, -0.0151, 0.0719, 0.0258, -0.0357, 0.0),
    5: (1.36, -0.000429, 0.0371, 0.0149, -0.00942, -0.00609, 0.0125, -0.0162, 0.029, 0.0),
    6: (5.53, -0.0226, 0.0946, -0.119, 0.00154, 0.00345, 0.0269, 0.00296, -0.0169, 0.0),
    7: (-7.23, -0.162, 0.00348, 0.099, -0.0937, 0.0216, -0.00378, 0.0094, 0.00217, -0.00304),
    8: (-8.33, -0.198, -0.12, 0.0913, 0.00599, 0.00343, -0.0028, -0.00148, -7.9e-05, 0.000204),
    9: (-4.52, -0.0433, -0.132, 0.114, -0.0278, -0.00334, 0.00085, 0.000644, -0.000151, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.154, None),  # 1
    (1.855, 0.723, 1.535),
    (-6.475, 0.038, None),
    (-50.724, 0.597, 1.64),
    (3.319, 0.806, None),  # 5
    (-4.834, 0.918, 1.535),
    (-1.566, 0.176, None),
    (3.354, 0.63, 1.535),
    (0.986, 0.362, None),
    (INF, 0.1, 1.518),  # 10
    (INF, 0.65, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498064B2/embodiment-7")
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
