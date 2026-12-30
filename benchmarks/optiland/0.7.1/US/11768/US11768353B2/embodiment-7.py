"""Miniature camera lens, 4 elements, 2.79 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.2493, -0.0614, 0.51543, -8.4203, 73.313, -392.47, 1299.9, -2592.7, 2849.6, -1325.0),
    3: (99.0, -0.23067, 0.91841, -8.2506, 46.62, -171.77, 405.67, -583.97, 461.77, -152.31),
    4: (-96.6582, -0.68263, 2.7823, -12.456, 32.745, -32.021, -54.505, 207.51, -247.07, 107.79),
    5: (4.5708, -0.79409, 3.1718, -12.356, 34.655, -67.986, 93.302, -84.608, 45.036, -10.578),
    6: (-99.0, -0.29987, 0.43942, 1.0472, -11.629, 43.561, -94.601, 121.55, -84.538, 24.379),
    7: (-1.0615, 0.8239, -3.123, 10.537, -26.375, 45.58, -52.234, 37.508, -15.126, 2.5943),
    8: (-99.0, -0.46637, 0.80965, -0.93459, 0.53748, 0.015687, -0.19806, 0.10939, -0.025688, 0.0023215),
    9: (-5.5315, -0.25778, 0.33631, -0.33212, 0.21671, -0.092258, 0.025115, -0.0041428, 0.00036571, -1.2469e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.0793, None),  # 1
    (1.6995, 0.7269, 1.55),
    (300.0, 0.2976, None),
    (6.6442, 0.2345, 1.67),
    (2.4541, 0.2454, None),  # 5
    (-30.0, 0.7964, 1.55),
    (-0.655, 0.03, None),
    (-76.7303, 0.4166, 1.55),
    (0.6708, 0.5214, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.3494, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11768353B2/embodiment-7")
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
