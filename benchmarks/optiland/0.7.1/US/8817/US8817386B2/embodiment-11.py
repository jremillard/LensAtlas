"""Miniature camera lens, 4 elements, 4.47 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.811937, 0.0156425, 0.0647889, -0.241681, 0.607479, -0.947937, 0.779368, -0.264478),
    3: (17.1037, 0.0158107, -0.023881, -0.0792954, 0.290103, -0.943262, 1.14564, -0.457426),
    4: (95.28, 0.0397654, 0.0048122, -0.0777967, 0.445609, -1.54609, 1.92714, -0.784276),
    5: (-22.005, 0.187173, -0.0539089, -0.10629, 0.839435, -1.63419, 1.37236, -0.330834),
    7: (6.00641, -0.174767, 0.357886, -1.15608, 2.22283, -2.34596, 1.4215, -0.406369),
    8: (-34.0456, -0.373038, 0.391514, -0.358871, 0.154522, 0.0453333, -0.0504446, 0.00856125),
    9: (-6.60094, -0.246727, 0.0735557, -0.00712087, 0.000205192, -4.3708e-06, -1.89178e-05, 3.62066e-06),
    10: (-4.52613, -0.175824, 0.073217, -0.0238863, 0.00421842, -9.44743e-05, -9.76173e-05, 1.18045e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.267, None),  # 1
    (1.48448, 0.948, 1.544),
    (-8.02, 0.04, None),
    (-20.8166, 0.25, 1.64),
    (2.68751, 0.242, None),  # 5
    (INF, 0.338, None),
    (-2.71458, 0.497, 1.64),
    (-3.1393, 0.572, None),
    (1.67514, 0.532, 1.544),
    (1.39017, 0.5, None),  # 10
    (INF, 0.3, 1.516),
    (INF, 0.673, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/embodiment-11")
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
