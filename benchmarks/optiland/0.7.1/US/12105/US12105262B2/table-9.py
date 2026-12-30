"""Camera lens, 5 elements, 16.0040 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0002, 0.00014619, 6.643e-06, -7.1023e-08, 4.109e-09, -9.6544e-11),
    2: (-0.1099, 0.00025803, 6.6405e-06, -1.0307e-07, 6.7656e-09, -1.1955e-10),
    9: (-86.55, -0.00029169, 4.4067e-06, -2.7553e-06, 2.3171e-07, -9.0968e-09),
    10: (-14.1873, -0.00020187, -7.3405e-06, -1.5609e-07, 9.2933e-09, -3.5692e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-10.9072, 2.4962, 1.59),  # 1
    (-13.8437, 0.0365, None),
    (INF, 4.8271, None),
    (25.8416, 2.9648, 1.61),
    (-13.7344, 0.1, None),  # 5
    (7.8967, 3.1069, 1.64),
    (-103.918, 1.7992, 1.76),
    (5.0453, 1.7333, None),
    (-54.5695, 5.0011, 1.72),
    (-27.4251, 2.7376, None),  # 10
    (INF, 0.55, 1.52),
    (INF, 2.0, None),
    (INF, 0.5, 1.52),
    (INF, 0.5509, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12105262B2/table-9")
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
