"""Wide-angle projection lens with even light, 49.1 mm, F/3. Optiland 0.7.1.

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
DISTANCE = 1030.987  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.2278e-05, 5.9689e-08, -6.0642e-10, 4.5981e-12, -1.5098e-14, 2.2978e-17),
    2: (0.0, 7.2983e-06, 1.5581e-07, -1.5411e-09, 6.2181e-12, 2.6556e-14, -1.1399e-16),
    4: (0.0, -7.2983e-06, -1.5581e-07, 1.5411e-09, -6.2181e-12, -2.6556e-14, 1.1399e-16),
    5: (0.0, -1.2278e-05, -5.9689e-08, 6.0642e-10, -4.5981e-12, 1.5098e-14, -2.2978e-17),
    13: (0.0, -1.8416e-06, 1.8305e-10, -8.9895e-14, 1.1557e-17, 7.6324e-21, -1.3759e-24),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.7376, 5.5, 1.49378),  # 1
    (16.4354, 14.46, None),
    (INF, 8.676, None),
    (-16.4354, 5.5, 1.49378),
    (-23.7376, 0.7, None),  # 5
    (149.1692, 9.8, 1.8108),
    (-58.3276, 10.2857, None),
    (-94.3722, 2.8, 1.81264),
    (47.5779, 27.9659, 1.51872),
    (-68.9731, 0.28, None),  # 10
    (103.6153, 15.0, 1.64128),
    (-1178.895, 0.28, None),
    (67.1063, 16.0, 1.49378),
    (INF, 44.2202, None),
    (INF, 7.5, 1.52458),  # 15
    (INF, 0.0007, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5200861A/table-6")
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
