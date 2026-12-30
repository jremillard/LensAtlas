"""Dot projector lens, 3 lenses, 4.5 mm, NA 0.18. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.5046, 0.49858, -2.9917, 16.295, -48.718, 73.856, -53.254, 14.479),
    2: (0.0, 0.27309, -6.0898, 65.975, -440.49, 1571.2, -2827.1, 2042.4),
    3: (1.9769, -0.17925, -15.357, 334.39, -4744.8, 36273.0, -138310.0, 210880.0),
    4: (-2.1392, 0.95422, 5.5391, -163.55, 2651.9, -24603.0, 128680.0, -282070.0),
    5: (-0.0366, -0.091875, 0.39229, -7.55, 55.949, -222.1, 442.07, -351.49),
    6: (-0.4217, -0.035125, 0.0021562, -0.22127, 0.71048, -1.3457, 1.2428, -0.48025),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.8989, 0.6477, 1.63),  # 1
    (-9.3343, 0.2812, None),
    (-1.2916, 0.28, 1.63),
    (0.7953, 0.9712, None),
    (-1.8045, 0.8499, 1.79),  # 5
    (-1.0985, -0.3, None),
    (INF, 700.0, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11714266B2/example-2")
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
