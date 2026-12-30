"""Wide-angle projection lens with even light, 35 mm, F/2. Optiland 0.7.1.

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
DISTANCE = 864.5035  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.9155e-05, 2.2463e-07, -5.7949e-09, 9.9282e-11, -6.8862e-13, 1.9504e-15),
    2: (0.0, 6.5098e-05, 5.6798e-07, 4.46e-09, -1.3934e-10, 1.6961e-12, 1.6243e-15),
    4: (0.0, -6.5098e-05, -5.6798e-07, -4.46e-09, 1.3934e-10, -1.6961e-12, -1.6243e-15),
    5: (0.0, -4.9155e-05, -2.2463e-07, 5.7949e-09, -9.9282e-11, 6.8862e-13, -1.9504e-15),
    13: (0.0, -2.3027e-06, -1.5752e-09, -6.6567e-13, -9.0928e-15, 1.7995e-17, -5.3345e-21),
    14: (0.0, 1.8696e-06, -5.2905e-09, -4.4993e-13, 4.0746e-16, 1.896e-18, 3.867e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (22.6738, 6.0, 1.49354),  # 1
    (14.4544, 7.61, None),
    (INF, 3.8714, None),
    (-14.4544, 6.0, 1.49354),
    (-22.6738, 0.5, None),  # 5
    (-43.2373, 5.0, 1.74795),
    (-30.2256, 0.2, None),
    (INF, 6.0, 1.74795),
    (-51.6464, 10.5351, None),
    (-575.6311, 2.0, 1.81265),  # 10
    (32.7772, 23.5201, 1.51872),
    (-41.7643, 0.2, None),
    (43.4795, 13.5, 1.49354),
    (4001.641, 28.166, None),
    (INF, 7.5, 1.52458),  # 15
    (INF, 0.0144, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-4")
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
