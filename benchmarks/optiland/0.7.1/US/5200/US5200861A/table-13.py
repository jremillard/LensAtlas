"""Wide-angle projection lens with even light, 48.6 mm, F/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1026.931  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1652e-06, 1.6477e-07, -1.1785e-09, 4.6238e-12, -8.9805e-15, 7.24e-18),
    2: (0.0, -3.1867e-06, 2.2815e-07, -3.698e-09, 3.0597e-11, -1.2642e-13, 2.1285e-16),
    4: (0.0, 1.0187e-05, -5.59e-07, 7.0504e-09, -5.6198e-11, 2.265e-13, -3.6485e-16),
    5: (0.0, -1.459e-06, -6.5322e-08, 3.9611e-10, -1.7857e-12, 3.6369e-15, -6.0169e-19),
    13: (0.0, -3.2759e-06, 4.1121e-10, -4.1352e-13, 2.6198e-16, -8.4179e-20, 1.7419e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.9168, 5.5, 1.49378),  # 1
    (15.6657, 20.43, None),
    (INF, 11.1508, None),
    (-18.4427, 5.5, 1.49378),
    (-22.17, 0.2, None),  # 5
    (-4383.696, 13.0, 1.51872),
    (-30.4903, 16.1968, None),
    (366.0689, 27.0, 1.51872),
    (-39.5008, 3.5, 1.81264),
    (-417.097, 0.2, None),  # 10
    (60.7265, 11.0, 1.51872),
    (103.6803, 3.5, None),
    (77.5843, 10.0, 1.49378),
    (-500.0, 37.9922, None),
    (INF, 7.5, 1.52458),  # 15
    (INF, 0.0062, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-13")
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
