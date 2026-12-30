"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00011048, -5.9261e-07, -6.2026e-10, -6.073e-11),
    14: (0.0, -1.0222e-05, 9.5822e-08, -2.2265e-09, 1.2981e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.594, 2.0, 1.804),  # 1
    (11.115, 2.3, None),
    (15.508, 2.0, 1.59015),
    (11.516, 2.46, None),
    (44.149, 4.67, 1.84666),  # 5
    (-27.734, 0.1, None),
    (15.177, 3.63, 1.84666),
    (8.706, 18.83, None),
    (-116.515, 6.24, 1.7725),
    (-19.825, 0.1, None),  # 10
    (56.922, 1.5, 1.84666),
    (12.677, 9.11, 1.741),
    (-65.032, 0.1, None),
    (13.69, 5.37, 1.6691),
    (78.206, 5.58, None),  # 15
    (INF, 6.0, 1.49782),
    (INF, 0.0003148573, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5513045A/table-3")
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
