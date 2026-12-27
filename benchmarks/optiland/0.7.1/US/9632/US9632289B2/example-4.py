"""US9632289B2/example-4: camera lens, 13 elements, 51.51 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.51 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (3572.1034, 1.25, (1.92286, 18.9)),  # 1
    (31.1032, 5.53, (1.59522, 67.74)),
    (-61.9607, 0.1, None),
    (27.163, 4.23, (1.80348, 40.44)),
    (-151.2957, 1.6, None),  # 5
    (-77.4745, 1.1, (1.73077, 40.5)),
    (19.9999, 2.44, None),
    (-118.8541, 0.94, (1.51742, 52.43)),
    (24.3828, 2.3, (2.00272, 19.32)),
    (44.7941, 9.82, None),  # 10
    (45.5422, 3.05, (1.95906, 17.47)),
    (-176.2993, 2.87, None),
    (INF, 12.75, None),  # 13: stop
    (-42.6052, 0.95, (1.84666, 23.78)),
    (26.7889, 4.14, (1.72916, 54.68)),  # 15
    (-33.747, 0.25, None),
    (109.0738, 2.34, (1.804, 46.58)),
    (-116.3258, 2.57, None),
    (54.6146, 2.8, (2.001, 29.13)),
    (293.3249, 1.55, None),  # 20
    (-85.7108, 1.0, (1.84666, 23.78)),
    (24.0427, 2.8, None),
    (28.1094, 3.01, (1.834, 37.16)),
    (75.4021, 1.0, None),
    (INF, 1.22, (1.5168, 64.2)),  # 25
    (INF, 23.99, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    4: (-0.84756919, -2.1583493e-05, 5.6957464e-06, -6.5285272e-07, 3.4020832e-08, -6.1704618e-09, 1.2766058e-09, -1.0533986e-10, 8.4305104e-12, -1.3714082e-12, 1.0328763e-13, -1.2723307e-15, -1.4682721e-17, -8.0818418e-18, 2.2163163e-19),
    7: (-0.11562297, -5.1936462e-05, 1.0890206e-05, -4.4664959e-06, 8.4641678e-07, -2.1908145e-07, 4.0961581e-08, -3.2411223e-09, -1.0668652e-10, 3.1674987e-11, -1.3490464e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9632289B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
