"""Projection lens for a television tube, 56.397 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.072e-06, -4.5e-09, -2.493e-12, 1.564e-15, 1.921e-18, -2.267e-22),
    2: (0.0, -4.22e-06, -4.618e-09, 1.231e-12, 2.687e-15, 8.029e-19, -8.214e-22),
    3: (0.0, 4.01e-06, -7.677e-11, -5.307e-13, -4.079e-16, 8.889e-20, 3.495e-22),
    4: (-1.0, 5.604e-06, 9.357e-10, -2.048e-12, -1.806e-15, -7.616e-20, 2.017e-21),
    7: (0.0, -2.685e-06, 4.095e-09, -1.118e-11, 6.657e-15, 1.994e-17, -1.745e-20),
    8: (0.01, 6.001e-07, 2.433e-09, -4.362e-13, 2.693e-16, 3.526e-18, 1.715e-21),
    9: (0.0, -6.225e-06, 9.927e-09, 1.517e-13, -6.698e-15, -2.089e-18, 2.064e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (53.327, 7.778, 1.492),  # 1
    (138.425, 6.197, None),
    (-50.009, 5.556, 1.492),
    (-77.176, 0.484, None),
    (53.1, 15.507, 1.542),  # 5
    (-83.602, 13.899, None),
    (-117.679, 7.778, 1.492),
    (-54.614, 20.193, None),
    (-30.32, 6.0, 1.527),
    (-47.222, 5.0, 1.412),  # 10
    (-350.0, 6.0, 1.527),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4682862A/table-5")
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
