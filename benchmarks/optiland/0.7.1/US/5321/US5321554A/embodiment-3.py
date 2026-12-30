"""Wide-angle lens, 12 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1333.575, 9.868, 1.7481),  # 1
    (106.71, 98.305, None),
    (221.38, 23.026, 1.713),
    (138.762, 106.382, 1.59507),
    (923.259, 1.315, None),  # 5
    (192.744, 9.868, 1.6516),
    (109.801, 32.894, None),
    (187.842, 16.447, 1.7481),
    (88.457, 132.099, 1.62004),
    (356.513, 1.315, None),  # 10
    (139.6, 13.157, 1.5168),
    (348.181, 24.342, None),
    (178.124, 19.736, 1.5168),
    (-108.565, 6.578, 1.79668),
    (311.912, 11.184, None),  # 15
    (-2911.027, 4.605, 1.80384),
    (158.548, 34.21, 1.5168),
    (-112.805, 1.315, None),
    (342.313, 29.605, 1.5168),
    (-239.277, 258.613, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5321554A/embodiment-3")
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
