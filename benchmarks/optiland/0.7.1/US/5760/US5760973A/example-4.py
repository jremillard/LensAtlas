"""Camera lens, 7 elements, 28.8 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (3.4096, -0.00024743, -8.4278e-07, -4.4788e-08, 5.6849e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-16.781, 0.9, 1.64019),  # 1
    (53.983, 0.1, None),
    (13.909, 3.18, 1.834),
    (-12.759, 0.8, 1.77121),
    (-42.16, 0.8, None),  # 5
    (INF, 2.59, None),
    (-10.354, 0.8, 1.56606),
    (-27.026, 0.1, None),
    (25.935, 3.51, 1.834),
    (-7.498, 0.8, 1.7144),  # 10
    (-42.443, 1.21, None),
    (-17.345, 1.0, 1.5416),
    (146.562, 20.330127, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760973A/example-4")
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
