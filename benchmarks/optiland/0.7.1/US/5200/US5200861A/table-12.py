"""Wide-angle projection lens with even light, 48 mm, F/3. Optiland 0.7.1.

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
DISTANCE = 1004.384  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.4634e-06, 4.7695e-08, 4.6866e-10, 2.1849e-12, -4.465e-15, 3.4118e-18),
    2: (0.0, 1.5629e-05, -1.294e-07, -2.754e-10, 1.0827e-11, -5.2229e-14, 7.3752e-17),
    4: (0.0, -8.9157e-06, -3.2675e-09, -4.327e-10, 2.5434e-12, -7.4108e-15, 5.7722e-18),
    5: (0.0, -1.3761e-05, 3.2223e-08, -2.8187e-10, -8.8409e-13, -1.424e-15, 6.8811e-19),
    11: (0.0, -1.9635e-06, 4.7273e-10, 1.91325e-13, -3.7657e-16, 2.0398e-19, -3.8569e-23),
    12: (0.0, 8.551e-07, 8.6817e-11, -5.9245e-15, 2.541e-18, -9.5451e-22, -1.3381e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.551, 5.5, 1.49354),  # 1
    (17.4872, 19.9, None),
    (INF, 15.8001, None),
    (-23.4278, 5.5, 1.49354),
    (-34.1799, 0.2, None),  # 5
    (-3692.633, 14.0, 1.59142),
    (-45.1257, 21.4848, None),
    (120.8268, 28.0, 1.59142),
    (-51.8789, 3.5, 1.81265),
    (1243.322, 0.2, None),  # 10
    (85.8452, 8.0, 1.49354),
    (994.1133, 0.2, None),
    (91.167, 19.0, 1.59142),
    (-700.0, 47.4133, None),
    (INF, 7.5, 1.52458),  # 15
    (INF, -0.2186, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-12")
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
