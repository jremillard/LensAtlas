"""Projection television lens, 5 lenses, F/1, f = 86.4 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 806.52  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.126, -1.517e-06, -6.855e-11, 1.759e-13, -3.102e-17),
    2: (0.0, -1.57e-06, 1.679e-09, -5.433e-13, 8.809e-17),
    3: (0.0, 7.897e-06, -2.863e-09, 8.784e-13, -1.438e-16),
    4: (0.0, 7.516e-06, -4.235e-09, 1.396e-12, -2.203e-16),
    7: (0.0, -1.47e-06, -3.265e-09, 4.107e-13, 9.514e-16),
    8: (0.0, -2.359e-07, -2.546e-09, 3.231e-13, 9.907e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.8, 6.361, 1.492),  # 1
    (251.907, 12.804, None),
    (-94.869, 4.7, 1.492),
    (-176.023, 21.624, None),
    (58.229, 33.931, 1.519),  # 5
    (-291.526, 9.901, None),
    (378.317, 4.5, 1.491),
    (3028.661, 41.479, None),
    (-48.766, 3.2, 1.624),
    (INF, 4.5, 1.433),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-13")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
