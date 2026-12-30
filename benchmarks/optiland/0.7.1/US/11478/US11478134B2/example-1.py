"""Endoscope objective, 45 elements, 4 mm, f/6.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 65
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K
    3: (-0.2024,),
    4: (-0.2024,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.54, 1.769),  # 1
    (INF, 0.27, None),
    (INF, 1.63, 1.80625),
    (1.022, 0.72, None),
    (INF, 14.5, 1.883),  # 5
    (-8.28, 1.83, None),
    (26.096, 2.62, 1.72047),
    (5.403, 3.63, 1.618),
    (-10.919, 7.06, None),
    (-3.981, 0.8, 1.71736),  # 10
    (5.778, 2.24, 1.883),
    (-11.851, 0.8, None),
    (17.8, 3.64, 1.7725),
    (195.508, 7.2, None),
    (INF, 5.03, None),  # 15
    (19.696, 29.78, 1.7725),
    (INF, 0.81, None),
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),
    (-15.28, 2.62, None),  # 20
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),
    (INF, 29.78, 1.7725),
    (-19.696, 5.03, None),  # 25
    (INF, 5.03, None),
    (19.696, 29.78, 1.7725),
    (INF, 0.81, None),
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),  # 30
    (-15.28, 2.62, None),
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),
    (INF, 29.78, 1.7725),  # 35
    (-19.696, 5.03, None),
    (INF, 5.03, None),
    (19.696, 29.78, 1.7725),
    (INF, 0.81, None),
    (25.555, 6.02, 1.497),  # 40
    (-8.033, 2.75, 1.7725),
    (-15.28, 2.62, None),
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),  # 45
    (INF, 29.78, 1.7725),
    (-19.696, 5.03, None),
    (INF, 5.03, None),
    (19.696, 29.78, 1.7725),
    (INF, 0.81, None),  # 50
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),
    (-15.28, 2.62, None),
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),  # 55
    (-25.555, 0.81, None),
    (INF, 29.78, 1.7725),
    (-19.696, 5.03, None),
    (INF, 5.03, None),
    (19.696, 29.78, 1.7725),  # 60
    (INF, 0.81, None),
    (25.555, 6.02, 1.497),
    (-8.033, 2.75, 1.7725),
    (-15.28, 1.31, None),
    (INF, 1.31, None),  # 65
    (15.28, 2.75, 1.7725),
    (8.033, 6.02, 1.497),
    (-25.555, 0.81, None),
    (INF, 29.78, 1.7725),
    (-19.696, 0.95, None),  # 70
    (INF, 3.4, 1.8061),
    (INF, 7.9, 1.8061),
    (INF, 3.4, 1.8061),
    (INF, 0.22, None),
    (708.111, 5.44, 1.883),  # 75
    (-15.662, 4.87, None),
    (-8.283, 1.52, 2.0033),
    (33.398, 10.04, 1.804),
    (-13.096, 0.23, None),
    (2041.51, 4.03, 1.497),  # 80
    (-34.812, 7.34, None),
    (INF, 4.08, 1.76819),
    (INF, 4.08, None),
    (INF, 0.95, 1.7682),
    (INF, 0.14, None),  # 85
    (INF, 4.08, 1.8061),
    (INF, 7.26, 1.8061),
    (INF, 4.08, 1.8061),
    (INF, 0.39, None),
    (16.318, 4.08, 1.497),  # 90
    (-147.835, 0.41, None),
    (10.228, 4.19, 1.497),
    (12.274, 3.16, None),
    (-47.057, 0.95, 1.69895),
    (8.537, 3.78, None),  # 95
    (19.153, 8.16, 1.83481),
    (-46.376, 20.77, None),
    (INF, 1.07, 1.52113),
    (INF, 0.68, None),
    (INF, 0.53, 1.51633),  # 100
    (INF, 1.09, None),  # 101
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11478134B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
