"""Wide-angle lens, 7 elements, 4.444 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-13.164, 0.0019897, -0.0038846, 7.7823e-05, 7.09e-05, 1.9909e-05, -3.5866e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.9984, -0.0059705, 0.0013948, 0.00055458, -0.00027302, 4.1795e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 0.0, -0.002853, 0.0, -0.00024445, 0.0, -0.00016345, 0.0, 4.56e-05, 0.0, -1.191e-06, 0.0, -2.8829e-06, 0.0, 3.7299e-07),
    6: (-1.2776, 0.0, -0.0021923, 0.0, -0.00018841, 0.0, 2.9253e-05, 0.0, -3.037e-06, 0.0, 1.3006e-06, 0.0, -7.5351e-07, 0.0, 1.0351e-07),
    11: (1.6704, 0.0, -0.00016837, 0.0, -0.00037772, 0.0, 0.00014336, 0.0, -1.4841e-05, 0.0, -1.3924e-06, 0.0, 5.9317e-07, 0.0, -4.0716e-08),
    12: (-12.851, 0.0, -0.013959, 0.0, 0.0037007, 0.0, -0.00071212, 0.0, 0.00010406, 0.0, -8.9253e-06, 0.0, 4.465e-07, 0.0, -5.2746e-09),
    13: (0.0, -0.0049415, 0.0069582, -0.010326, 0.00083733, 0.0012836, -0.00026243, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.22566, -0.0029192, -0.017274, -0.0018161, 0.00067446, 0.00060126, -0.00016625, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.745, 1.0, 1.7725),  # 1
    (3.158, 0.726, None),
    (3.869, 2.814, 1.72916),
    (2.672, 1.133, None),
    (-11.73, 3.299, 1.82115),  # 5
    (-5.251, -0.259, None),
    (INF, 0.337, None),
    (6.295, 2.814, 1.4971),
    (-6.524, 0.8, 1.94595),
    (81.914, 0.877, None),  # 10
    (7.625, 1.839, 1.58313),
    (-3.786, 0.476, None),
    (9.457, 0.955, 1.58313),
    (3.773, 0.45, None),
    (INF, 0.3, 1.5168),  # 15
    (INF, 2.931, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12601895B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
