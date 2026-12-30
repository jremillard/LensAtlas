"""Projection television lens with plastic aspheres, 13.1 mm F/3, embodiment 12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.66  # no value depends on it
DISTANCE = 635.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (83.51789, 2.996011e-05, -5.60335e-08, 8.894339e-11, -5.843887e-14, -3.640388e-18, 3.114481e-20),
    2: (-31.94053, 2.445142e-05, -6.103844e-08, 1.027784e-10, -7.754485e-14, 7.95714e-18, 1.208113e-20),
    17: (-31.27388, 1.877552e-05, -1.893499e-07, -3.406045e-10, 7.957195e-13, -3.597344e-15, 1.302733e-17),
    18: (-0.1752637, 4.354253e-05, -1.080345e-07, -3.745958e-10, 1.359597e-12, -8.899236e-16, -2.429771e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-841.9209, 3.203478, 1.489992),  # 1
    (-5231.554, 1.095062, None),
    (69.51901, 2.734992, 1.835),
    (20.32793, 11.6905, None),
    (-43.21449, 12.99298, 1.740779),  # 5
    (-65.22959, 0.2498337, None),
    (53.61654, 1.500052, 1.72),
    (32.30624, 14.56074, None),
    (37.5226, 12.9999, 1.76182),
    (-331.5616, 14.39014, None),  # 10
    (INF, 10.73627, None),
    (-21.70731, 1.514359, 1.7552),
    (19.60065, 4.571194, 1.757),
    (-52.34443, 2.161839, None),
    (28.50746, 12.52248, 1.691),  # 15
    (-45.47605, 1.647272, None),
    (67.77147, 1.494541, 1.489992),
    (387.8449, 5.0, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.600438, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-12")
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
