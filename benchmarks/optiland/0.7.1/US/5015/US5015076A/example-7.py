"""Projection television lens, 8 lenses, F/1.2, f = 136.03 mm. Optiland 0.7.1.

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
DISTANCE = 1108.2  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.3581e-07, -3.655e-11, 9.8494e-15, -1.6146e-18),
    11: (0.0, -2.3397e-07, 4.3022e-11, 5.1789e-14, -3.6507e-18),
    12: (0.40154, 2.7161e-07, -4.9434e-11, 7.7199e-14, -2.7088e-17),
    13: (1.705, -8.7902e-08, -1.3213e-11, 1.3403e-15, 8.3676e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (212.021, 14.5, 1.71641),  # 1
    (-1140.618, 1.0, None),
    (85.305, 15.0, 1.69686),
    (173.34, 10.5, None),
    (INF, 4.0, 1.7049),  # 5
    (77.595, 56.0, None),
    (92.547, 26.0, 1.59161),
    (-121.6, 3.5, 1.62443),
    (-274.568, 35.8, None),
    (1151.15, 6.5, 1.49425),  # 10
    (-233.153, 23.73, None),
    (-95.121, 7.0, 1.49425),
    (-100.986, 6.5, None),
    (-71.996, 3.2, 1.62443),
    (INF, 20.8, 1.41),  # 15
    (INF, 7.0, 1.5423),
    (INF, 0.0, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5015076A/example-7")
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
