"""Projection television lens with plastic aspheres, 13.09 mm F/3, embodiment 13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.65  # no value depends on it
DISTANCE = 635.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (100.0001, 3.248251e-05, -6.08689e-08, 8.837601e-11, -5.15408e-14, -1.035071e-17, 3.153386e-20),
    2: (44.0595, 2.743487e-05, -6.547972e-08, 9.606841e-11, -6.205737e-14, 6.565884e-18, 5.537783e-21),
    17: (-65.98609, 1.411972e-05, -1.725094e-07, -2.775721e-10, 1.083998e-12, -3.542026e-15, 1.19586e-17),
    18: (-41.30937, 3.367615e-05, -9.468725e-08, -4.292242e-10, 1.30916e-12, -9.331098e-16, 7.748371e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-599.2092, 2.676792, 1.489992),  # 1
    (1391.308, 1.257861, None),
    (66.66451, 2.647799, 1.816),
    (21.26742, 19.55055, None),
    (-35.03642, 13.00301, 1.78446),  # 5
    (-47.82944, 0.6216297, None),
    (41.01784, 2.029422, 1.743065),
    (30.87222, 17.37111, None),
    (37.60808, 5.001567, 1.74077),
    (-1593.841, 11.22675, None),  # 10
    (INF, 14.70783, None),
    (-24.7878, 1.500387, 1.80518),
    (26.28332, 4.117082, 1.787854),
    (-56.46642, 0.3882194, None),
    (34.20678, 12.38591, 1.755),  # 15
    (-40.88545, 0.5457473, None),
    (86.75544, 1.495717, 1.489992),
    (186.7659, 5.0, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.598574, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-13")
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
