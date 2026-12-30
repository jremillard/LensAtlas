"""Projection lens for a television tube, 140.5 mm, F/1.1. Optiland 0.7.1.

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
DISTANCE = 3351.2  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.3340655e-07, -2.9119908e-12, -5.5114775e-16, -2.1577888e-19),
    2: (0.0, 6.4596038e-09, 7.1057074e-12, -2.7987945e-16, -8.9482018e-20),
    3: (0.0, 6.3927556e-07, -7.3880579e-11, 6.8221852e-15, -1.8996932e-19),
    4: (0.0, 4.807935e-07, -7.2752777e-11, 6.3614033e-15, -2.7790814e-19),
    12: (0.0, -6.762637e-07, 3.808941e-11, -9.4123237e-16, -3.4484476e-20),
    13: (0.0, -4.068044e-07, -1.287031e-11, 3.5311983e-14, -1.1520449e-17),
    14: (0.0, 1.2343037e-07, -1.7756649e-10, 9.3258252e-14, -1.9751972e-17),
    15: (0.0, -3.0583151e-08, -2.6169089e-11, 4.5657601e-15, 3.2707911e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (226.97, 9.0, 1.49217),  # 1
    (834.0, 27.67, None),
    (-98.553, 8.0, 1.49217),
    (-123.93, 17.68, None),
    (395.14, 30.0, 1.61089),  # 5
    (-161.07, 0.98, None),
    (-211.84, 4.5, 1.72692),
    (923.43, 15.17, None),
    (100.21, 42.0, 1.61934),
    (-154.42, 4.75, 1.65552),  # 10
    (-438.6, 24.67, None),
    (-398.6, 7.0, 1.49217),
    (-425.48, 41.88, None),
    (-59.39, 4.9, 1.49217),
    (-1730.4, 5.4, None),  # 15
    (INF, 6.5, 1.54212),
    (INF, 4.81, 1.43),
    (INF, 5.75, 1.57125),
    (INF, 0.0, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5212597A/embodiment-3")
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
print(json.dumps(out))
