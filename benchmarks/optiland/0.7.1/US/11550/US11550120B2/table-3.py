"""Miniature camera lens, 4 elements, 0.9994 mm, f/2.0414. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.800681, 0.2677063, -131.75, 8239.498, -249173.9, 3810196.0, -28557330.0, 83037200.0, 0.0, 0.0),
    3: (-699.2924, -5.396646, 181.2408, -7428.431, 256114.0, -6429725.0, 90963020.0, -516720100.0, 0.0, 0.0),
    5: (-14.03136, -18.66688, 155.5455, 6331.536, -344362.0, 7038025.0, -58291450.0, 7899108.0, 2342135000.0, -7817283000.0),
    6: (-4.65657, -20.70022, 462.1414, -7915.026, 86115.98, -568353.6, 2295657.0, -5219291.0, 3996043.0, 10084070.0),
    7: (-226.0879, -2.031115, 4.529216, -156.2223, 816.0027, 396.491, 6281.934, -6812.604, -1776870.0, 7235509.0),
    8: (-9.700554, -4.405551, 33.66285, -241.442, 1042.74, -2332.303, 1883.332, -1935.801, 10724.31, -11232.93),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (0.727726867, 0.219, 1.535),
    (-4.260379542, -0.01, None),
    (INF, 0.174, None),
    (-0.424865845, 0.281, 1.535),  # 5
    (-0.215521363, 0.018, None),
    (2.013813486, 0.145, 1.671),
    (0.354866619, 0.091, None),
    (INF, 0.145, 1.517),
    (INF, 0.382, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11550120B2/table-3")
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
