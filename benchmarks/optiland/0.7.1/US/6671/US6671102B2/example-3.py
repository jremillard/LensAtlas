"""Wide-angle projection lens, 26.9 mm, F/1.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.4592, 3.775e-06, 2.799e-08, -9.221e-11, 4.848e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.0, 7.98, 1.699),  # 1
    (146.613, 0.15, None),
    (28.222, 1.55, 1.489),
    (16.137, 7.26, None),
    (-83.696, 1.2, 1.61),  # 5
    (19.75, 4.39, None),
    (350.088, 15.38, 1.839),
    (-60.896, 7.91, None),
    (25.276, 6.15, 1.699),
    (-56.321, 1.76, None),  # 10
    (185.058, 1.2, 1.677),
    (21.683, 7.11, None),
    (-16.112, 1.05, 1.694),
    (54.741, 6.81, 1.615),
    (-27.483, 0.1, None),  # 15
    (-73.091, 3.93, 1.527),
    (-25.0941028858, 0.1, None),
    (41.462, 6.3, 1.661),
    (-72.28, 2.89, None),
    (INF, 25.61, 1.518),  # 20
    (INF, 0.09, None),
    (INF, 0.23, 1.763),
    (INF, 0.09, None),
    (INF, 0.5, 1.542),
    (INF, 0.09, None),  # 25
    (INF, 0.37, 1.462),
    (INF, 7.42029, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6671102B2/example-3")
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
