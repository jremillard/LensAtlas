"""Wide-angle lens, 3 elements, 0.89 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.044  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2224, -1.3055, 0.55074, -28.141, 0.0, 0.0, 0.0, 0.0),
    2: (-20.696, -1.742, -0.7156, 28.621, 0.0, 0.0, 0.0, 0.0),
    4: (-6.9503, -4.7868, 21.451, -797.39, 19005.0, -94560.0, 0.0, 0.0),
    5: (-7.6226, -12.148, 126.27, -1244.3, 9159.5, -22990.0, 0.0, 0.0),
    6: (-0.99558, -5.6843, 21.53, -53.532, 83.998, -70.743, 20.601, 2.3995),
    7: (-3.9951, -1.6872, 4.3809, -7.3765, 4.6844, 3.4379, -2.5197, -2.6819),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.469, 0.247, 1.603),  # 1
    (-1.912, -0.004, None),
    (INF, 0.228, None),
    (-0.408, 0.195, 1.586),
    (-0.353, 0.025, None),  # 5
    (0.469, 0.2, 1.586),
    (0.388, 0.22, None),
    (INF, 0.145, 1.517),
    (INF, 0.198, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146378B2/example-8")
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
