"""Wide-angle lens, 6 elements, 21.15 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.6299e-06, -1.4684e-08, -6.4865e-11, 1.8261e-13),
    9: (0.0, 3.2302e-05, 8.478e-07, -2.7757e-08, 3.334e-10),
    11: (0.0, 6.4096e-05, -2.5094e-07, 1.1385e-09, 9.2702e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.9601, 2.0, 1.6516),  # 1
    (11.8035, 18.104, None),
    (21.5082, 2.824, 1.7859),
    (-34.1116, 0.8, 1.58267),
    (-413.1548, 1.063, None),  # 5
    (INF, 1.271, None),
    (-31.4484, 2.2, 1.72151),
    (13.9583, 3.058, 1.755),
    (-20.9744, 15.141, None),
    (-10.1789, 1.65, 1.48749),  # 10
    (-16.2012, 7.069336, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-7")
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
