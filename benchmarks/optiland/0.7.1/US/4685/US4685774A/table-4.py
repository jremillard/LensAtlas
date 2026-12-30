"""Projection lens for a television tube, 78.46 mm, F/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.228e-07, -5.975e-10, 1.621e-13, -1.125e-17, -9.129e-20, -6.032e-23),
    2: (0.0, 7.572e-07, -7.962e-11, 1.91e-13, 1.329e-16, -1.08e-19, -2.983e-23),
    3: (-1.0, -4.326e-07, 6.723e-11, 4.057e-14, -1.047e-18, -3.139e-21, 4.742e-24),
    4: (-1.0, -3.014e-07, -5.533e-11, -7.621e-14, 7.864e-18, 1.77e-20, 7.948e-27),
    5: (0.01, -2.796e-06, 2.3e-09, -9.769e-13, 2.174e-15, -3.218e-18, 1.639e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (58.718, 7.0, 1.491),  # 1
    (121.874, 22.889, None),
    (100.773, 27.0, 1.491),
    (-65.053, 42.766, None),
    (-38.67, 2.0, 1.491),  # 5
    (INF, 6.869609, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4685774A/table-4")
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
