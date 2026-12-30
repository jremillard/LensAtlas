"""Camera lens, 10 elements, 54.999 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.9205e-06, -8.2092e-10, -6.123e-13, 4.8248e-16),
    14: (0.0, -4.3635e-06, 1.9076e-09, -3.1197e-12, 5.2124e-15),
    16: (0.0, 7.62e-06, -3.275e-09, 1.3957e-11, 9.5406e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.2573, 10.5212, 1.6968),  # 1
    (368.1818, 0.1, None),
    (60.428, 9.0618, 1.84666),
    (-153.2042, 2.5652, 1.75084),
    (26.2022, 8.4106, None),  # 5
    (437.3096, 5.7093, 1.7865),
    (-56.8526, 2.4, 1.71736),
    (177.6033, 2.9594, None),
    (INF, 4.3418, None),
    (-75.3357, 2.4, 1.65446),  # 10
    (37.7862, 10.8944, 1.7725),
    (-77.6001, 0.1, None),
    (55.9662, 7.3497, 1.7725),
    (-497.9182, 9.7991, None),
    (74.8443, 9.1592, 1.7725),  # 15
    (-1127.1015, 5.9744, None),
    (-33.6884, 2.4, 1.58921),
    (456.6253, 7.00499, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5835286A/embodiment-9")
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
