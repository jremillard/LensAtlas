"""Near-infrared lens, 4 elements, 2.4818 mm, f/2.199. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.0749, 0.445, -2.53, 4.22, 0.212, -13.2, 0.0),
    3: (0.0, -0.257, -0.599, -3.33, 13.2, -22.5, 15.6, 0.0),
    4: (0.0, -0.248, -1.72, 2.75, -0.825, 3.75, 0.0, 0.0),
    5: (0.0, 0.0388, 0.413, -4.23, 19.2, -34.5, 26.4, 0.0),
    6: (0.0, 0.159, -0.561, 0.247, 1.68, -0.922, -2.76, 0.0),
    7: (-0.77041, 0.859, -2.08, 4.19, -5.2, 5.27, -2.48, 0.0),
    8: (3.352184, -0.483, 0.139, 0.36, -0.523, 0.285, -0.0568, 0.0),
    9: (-5.69912, -0.351, 0.356, -0.296, 0.155, -0.0456, 0.00441, 0.000471),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.12476, None),  # 1
    (1.096272, 0.489626, 1.536),
    (9.392786, 0.114955, None),
    (-5.3966, 0.24, 1.536),
    (30.94121, 0.304479, None),  # 5
    (-1.19525, 0.455357, 1.536),
    (-0.6169, 0.136123, None),
    (2.878439, 0.309657, 1.536),
    (0.713182, 0.514822, None),
    (INF, 0.21, 1.5115),  # 10
    (INF, 0.3, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9864168B2/embodiment-3")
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
