"""Wide-angle lens, 2 elements, 0.281 mm, f/3.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.014  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 6.3833, 60.877, 20.059, 205.64, -17292.0, -55077.0),
    3: (0.0, 34.041, 579.55, 12425.0, 776650.0, 49493000.0, 4116400000.0),
    4: (-3.3331, 2.1316, -150.54, -10588.0, -822160.0, -53972000.0, -2872000000.0),
    5: (2.9591, 17.724, 2076.2, -60037.0, -25347000.0, 3193400000.0, -57530000000.0),
    7: (-17.3616, -34.555, 2521.4, -120660.0, -11444000.0, 992940000.0, -16919000000.0),
    8: (-0.441331964, 13.219, 19.084, -3812.1, -53213.0, 1410500.0, 1360200.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (INF, 0.148, 1.5311),
    (INF, 0.064, None),
    (-0.43552, 0.167, 1.6349),
    (-0.24944, 0.03, None),  # 5
    (INF, 0.099, None),
    (0.88007, 0.308, 1.5311),
    (-0.19526, 0.156, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12174343B2/example-8")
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
