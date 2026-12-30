"""Camera lens, 3 elements, 18 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.9  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    2: (0.33, -0.0001, -4e-05),
    3: (-8.07, 0.002, -6e-05),
    4: (-33.071, 0.003, -0.0002),
    5: (2.896, 0.004, -0.0002),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (4.762, 2.0, 1.537),
    (-12.024, 0.1, None),
    (-13.438, 0.898, 1.62),
    (6.244, 0.1, None),  # 5
    (4.317, 1.145, 2.119),
    (4.014, 1.0, None),
    (INF, 2.5, 1.519),
    (INF, 9.5, 1.519),
    (INF, 3.0, 1.519),  # 10
    (INF, 0.5, None),
    (INF, 0.21, 1.519),
    (INF, 0.1, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12517419B2/table-19")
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
