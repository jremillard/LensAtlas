"""Document scanner lens, 6 elements, 31.7 mm, f/4.5, 0.22 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 168.67  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.0003012, 5.423e-05, -1.456e-06, -2.218e-07, -5.272e-09, 6.993e-10, 7.045e-11, -4.134e-12),
    2: (-0.0168, 0.0003112, 0.0001064, -3.114e-06, 8.315e-08, 1.358e-08, -6.669e-10, -1.687e-10, 2.346e-11),
    7: (-1.8864, 7.287e-05, -4.863e-05, 5.291e-05, -1.622e-05, 2.282e-06, 2.368e-07, -1.329e-07, 1.316e-08),
    8: (-0.0002, -5.071e-05, 0.0001267, -2.03e-05, 2.21e-06, 3.387e-07, -6.166e-08, -7.181e-09, 1.262e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (80.78, 1.61, 1.58364),  # 1
    (21.52, 8.78, None),
    (19.14, 5.26, 1.83481),
    (-29.49, 1.03, 1.6668),
    (21.08, 2.9, None),  # 5
    (INF, 0.0, None),
    (18.97, 4.13, 1.53112),
    (41.99, 1.79, None),
    (-76.71, 3.39, 1.713),
    (-19.23, 10.73, None),  # 10
    (-12.78, 2.65, 1.76182),
    (-28.44, 18.65444, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7995291B2/example-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
