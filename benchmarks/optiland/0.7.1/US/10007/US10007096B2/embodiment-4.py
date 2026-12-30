"""Infrared lens, 3 elements, 1.11 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.055  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.068165, -0.092855, -1.73, -11.434, 310.5, -2334.9, 5032.4),
    4: (-66.204, -0.39781, -0.95082, 7.3878, 2.234, -161.6, 342.73),
    5: (-0.55086, 2.8075, -14.38, 134.82, -353.46, 325.16, -13.212),
    6: (-1.6842, -0.4237, 2.6819, 8.1475, -80.008, 494.79, -884.79),
    7: (-10.036, 2.1256, -20.101, 117.89, -492.89, 1150.1, -1212.3),
    8: (-6.3872, -0.21, 0.54441, -5.4072, -5.1579, 30.434, -29.698),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (INF, 0.0, None),
    (0.848, 0.364, 1.535),
    (-13.555, 0.173, None),
    (-0.416, 0.234, 1.6115),  # 5
    (-0.445, 0.03, None),
    (0.612, 0.236, 1.6115),
    (0.625, 0.358, None),
    (INF, 0.21, 1.517),
    (INF, 0.131, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10007096B2/embodiment-4")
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
