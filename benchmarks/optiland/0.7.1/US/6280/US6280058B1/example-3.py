"""Collector lens for microscope lighting, 4 elements, 18.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.93  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.5318, 4.5023e-06, -4.6244e-08, 1.3355e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-53.4008, 16.5411, 1.73844),  # 1
    (-12.8851, 2.0, None),
    (-38.4156, 8.0, 1.63212),
    (-83.6947, 27.0, None),
    (25.5379, 19.0, 1.52191),  # 5
    (-27.7365, 5.0, 1.63212),
    (32.5502, -4992.965, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6280058B1/example-3")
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
