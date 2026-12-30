"""Lithography lens with mirrors, 157 nm, NA 0.75, table 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1571  # um
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -7.79174e-09, 2.28326e-13, 6.62071e-18, -2.78267e-21, 3.2123e-25, -1.33467e-29),
    30: (0.0, 4.30988e-09, 5.79328e-15, 8.60442e-19, -6.44328e-23, 3.62692e-27, -7.05924e-32),
    37: (0.0, 2.9813e-08, 5.55237e-13, 8.29224e-18, 1.02908e-21, -5.19344e-25, 6.90328e-29),
    47: (0.0, 1.92521e-07, -2.49999e-11, -6.34108e-14, 1.47998e-16, -1.27297e-19, 4.06332e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (301.23036, 18.0, 1.55971),  # 1
    (9024.85717, 91.0, None),
    (INF, 372.485723, None),
    (INF, 0.0, None),
    (329.2439, 22.0, 1.55971),  # 5
    (710.76999, 19.293465, None),
    (-293.87906, 13.0, 1.55971),
    (-968.05522, 32.14545, None),
    (-127.26575, 14.0, 1.55971),
    (-404.63828, 12.941473, None),  # 10
    (INF, 1e-05, "mirror"),
    (219.31121, 12.941473, "mirror"),
    (404.63828, 14.0, 1.55971),
    (127.26575, 32.14545, None),
    (968.05522, 13.0, 1.55971),  # 15
    (293.87906, 19.293465, None),
    (-710.76999, 22.0, 1.55971),
    (-329.2439, 0.0, None),
    (INF, 369.485723, None),
    (INF, 95.01313, None),  # 20
    (INF, 60.0, None),
    (INF, -0.037541, None),
    (1056.88268, 35.0, 1.55971),
    (-406.34822, 175.0, None),
    (-271.71671, 20.0, 1.55971),  # 25
    (-344.2464, 1.0, None),
    (766.12486, 32.0, 1.55971),
    (-1402.78472, 10.220682, None),
    (385.79357, 35.000041, 1.55971),
    (559.312, 341.919072, None),  # 30
    (232.53878, 14.999813, 1.55971),
    (151.97593, 32.488787, None),
    (240.71208, 32.0, 1.55971),
    (2495.46807, 115.579649, None),
    (INF, -10.1611, None),  # 35
    (153.92754, 19.621815, 1.55971),
    (131.5632, 5.507542, None),
    (132.44534, 30.378652, 1.55971),
    (1119.94416, 20.794473, None),
    (120.32786, 33.748154, 1.55971),  # 40
    (-709.67342, 11.965434, None),
    (-214.74768, 7.5, 1.55971),
    (3292.437, 1.0, None),
    (108.37386, 35.374148, 1.55971),
    (453.20106, 1.0, None),  # 45
    (118.78841, 36.324916, 1.55971),
    (-564.84518, 12.070427, None),  # 47
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6665126B2/embodiment-7")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
