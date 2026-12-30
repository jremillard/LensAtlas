"""Wide-angle lens, 5 elements, 9 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000286, 5.386e-07, 1.369e-07),
    3: (0.0, -0.0001341, -2.486e-05, 3.926e-06),
    9: (0.0, -0.001158, 1.107e-06, -1.023e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.163, 1.5, 1.5114),  # 1
    (4.2, 5.71, None),
    (5.0, 2.5, 1.5114),
    (5.871, 1.83, None),
    (INF, 1.87, None),  # 5
    (8.596, 4.77, 1.77621),
    (-5.205, 1.4, 1.81264),
    (-38.184, 0.1, None),
    (8.81, 1.5, 1.5114),
    (8.918, 8.355793, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6825993B2/embodiment-2")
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
