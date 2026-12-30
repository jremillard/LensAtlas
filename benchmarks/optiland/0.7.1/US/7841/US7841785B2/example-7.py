"""Camera lens, 5 elements, 2.927 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0195, -0.00075, 0.122, -0.164, 0.89, -2.19, 4.9, 0.0, 0.0, 0.0),
    4: (24.3, 0.122, -0.491, 1.15, 0.023, -8.87, -3.57, -185.0, 843.0, 0.0),
    5: (10.9, 0.212, -1.32, 1.69, -3.12, 2.7, 28.2, 41.9, -1280.0, 5.02),
    8: (-136.0, -0.118, -0.0471, 0.001, -0.0352, -0.00631, -0.000261, 0.014, 0.0375, 0.0289),
    11: (-106.0, -0.122, 0.0134, -0.0188, -0.0151, 0.00797, 0.00414, -0.00386, 0.000295, 7.25e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.798, 0.339, 1.5071),  # 1
    (INF, 0.308, 1.5508),
    (INF, 0.109, 1.5737),
    (2.618, 0.207, None),
    (-1.816, 0.099, 1.5737),  # 5
    (INF, 0.375, 1.5508),
    (INF, 0.1, None),
    (3.325, 0.104, 1.5071),
    (INF, 0.304, 1.5531),
    (INF, 0.572, 1.5071),  # 10
    (3.856, 0.658, None),
    (INF, 0.006154, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7841785B2/example-7")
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
