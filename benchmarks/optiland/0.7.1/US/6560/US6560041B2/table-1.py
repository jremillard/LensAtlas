"""Wide-angle projection lens for a mirror chip, 11.28 mm, F/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.068172, -9.034348e-07, 2.14036e-09, -1.175769e-12, 2.708077e-16),
    2: (-1.161402, -4.055402e-07, -5.427e-10, 8.850174e-12, -1.234473e-14),
    12: (-6729.736862, -4.477155e-05, -1.779039e-07, 1.971636e-09, -1.147868e-11),
    20: (1.456989, 4.90962e-06, 2.77052e-09, 2.10359e-11, 3.6095e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (56.822, 5.0, 1.490901),  # 1
    (24.186, 12.13, None),
    (59.369, 2.0, 1.62041),
    (21.691, 12.58, None),
    (-32.19, 2.0, 1.744),  # 5
    (31.969, 4.46, None),
    (298.82, 4.99, 1.84666),
    (-50.963, 0.52, None),
    (31.151, 7.49, 1.65412),
    (-144.61, 23.39, None),  # 10
    (INF, 7.6, None),
    (-526.002, 0.1, 1.5202),
    (5513.648, 4.84, 1.497),
    (-12.03, 0.5, None),
    (-12.099, 2.0, 1.7552),  # 15
    (25.096, 6.93, 1.497),
    (-24.778, 0.51, None),
    (-85.7, 5.52, 1.497),
    (-23.628, 0.1, 1.5202),
    (-26.797, 0.5, None),  # 20
    (186.0, 6.04, 1.84666),
    (-39.674, 5.0, None),
    (INF, 27.0, 1.5168),
    (INF, 4.5, None),
    (INF, 2.75, 1.472),  # 25
    (INF, 1.55, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6560041B2/table-1")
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
