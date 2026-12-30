"""Infrared lens, 4 elements, 2.83 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.0191, 0.15332, -0.18249, 0.10711, -0.20703, 0.17302, -0.23955),
    4: (-155.65, -0.041795, -0.17196, 0.07975, -0.4748, 0.83547, -0.5445),
    5: (1.483, -0.038858, -0.73173, 0.9157, -0.23758, 1.0634, -1.0539),
    6: (-0.13136, 0.62002, -1.8227, 2.1553, -1.3229, 0.87879, -0.3623),
    7: (-12.853, 0.66162, -1.5202, 1.8806, -1.9691, 1.4179, -0.43701),
    8: (-19.603, -0.16757, 0.29851, -0.32589, 0.080249, 0.056261, -0.024346),
    9: (-0.97252, -0.36933, 0.19276, -0.10443, 0.041127, -0.008549, 0.000682),
    10: (-0.83679, -0.3304, 0.12796, -0.042692, 0.00858, -0.000841, 1.7e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.121, None),  # 1
    (INF, -0.121, None),
    (1.696, 0.456, 1.6235),
    (7.959, 0.507, None),
    (-2.048, 0.312, 1.6235),  # 5
    (-2.024, 0.209, None),
    (-1.24, 0.537, 1.6235),
    (-1.757, 0.112, None),
    (0.965, 0.578, 1.6235),
    (0.989, 0.703, None),  # 10
    (INF, 0.3, 1.517),
    (INF, 0.365, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10209495B2/embodiment-6")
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
