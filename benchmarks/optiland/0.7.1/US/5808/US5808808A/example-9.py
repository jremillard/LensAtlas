"""Wide-angle lens, 4 elements, 21.1 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.4559e-05, -5.7885e-08, 1.1807e-10, -8.9517e-14),
    2: (0.0, 2.2572e-05, 3.0307e-07, -5.2885e-09, 2.5601e-11),
    6: (-98.2562, 2.7067e-05, 1.5532e-06, -9.3752e-09, 1.2544e-10),
    7: (0.0, -0.00013304, -2.2163e-06, 4.9802e-08, -1.2215e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (38.286, 7.893, 1.497),  # 1
    (12.2307, 24.02, None),
    (INF, 0.9, None),
    (12.5107, 8.672, 1.6516),
    (-9.491, 1.0, 1.62364),  # 5
    (-56.0766, 6.636, None),
    (-14.8521, 8.879, 1.80518),
    (-32.76, 12.049735, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808808A/example-9")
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
