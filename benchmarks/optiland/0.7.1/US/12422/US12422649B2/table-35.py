"""Camera lens, 5 elements, 15.618 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (71.6939, -0.00049603, 1.5165e-06, -4.7359e-08, 5.9392e-09, -3.4119e-11),
    2: (99.0, -0.00031818, 4.598e-06, 1.5661e-07, -4.4997e-09, 2.2727e-10),
    9: (5.3926, -0.001696, -1.4345e-05, -5.267e-07, 4.0181e-08, -1.3345e-09),
    10: (0.0413, -0.0019489, -1.5998e-05, -7.3128e-07, 8.1147e-08, -3.7743e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-47.5994, 2.8826, 1.59),  # 1
    (-52.7269, 0.5, None),
    (INF, 1.3487, None),
    (16.5369, 2.637, 1.62),
    (-12.5699, 0.5, None),  # 5
    (-14.4792, 1.9289, 1.65),
    (7.2294, 4.533, 1.72),
    (-19.2769, 2.4498, None),
    (13.5148, 2.97, 1.6),
    (5.3, 1.5127, None),  # 10
    (INF, 1.05, 1.52),
    (INF, 3.2098, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12422649B2/table-35")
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
