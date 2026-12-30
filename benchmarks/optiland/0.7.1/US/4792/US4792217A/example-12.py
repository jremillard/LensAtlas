"""Projection television lens, 5 lenses, F/1, f = 85.92 mm. Optiland 0.7.1.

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
DISTANCE = 806.48  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.126, -8.962e-07, 3.131e-10, 2.479e-13, -8.831e-17),
    2: (0.0, -6.308e-07, 1.688e-09, -4.467e-13, 5.42e-17),
    3: (0.0, 7.541e-06, -3.216e-09, 8.173e-13, -1.173e-16),
    4: (0.0, 7.037e-06, -4.296e-09, 1.358e-12, -2.141e-16),
    7: (0.0, -1.887e-06, -3.089e-09, 1.007e-12, 1.71e-16),
    8: (0.0, -5.297e-07, -3.027e-09, 1.496e-12, 1.694e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (88.484, 7.471, 1.492),  # 1
    (546.304, 10.706, None),
    (-83.215, 4.45, 1.492),
    (-134.831, 20.295, None),
    (64.648, 38.571, 1.519),  # 5
    (-156.679, 15.265, None),
    (790.572, 4.542, 1.491),
    (1261.573, 34.0, None),
    (-47.203, 3.2, 1.624),
    (INF, 4.5, 1.433),  # 10
    (INF, 10.3, 1.542),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4792217A/example-12")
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
