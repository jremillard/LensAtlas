"""Projection television lens corrected for color, with 5 lenses, f = 102 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.33, 1.21e-07, -2.12e-11, 4.84e-15, -3.93e-19),
    4: (-0.01, 3.64e-07, 8.26e-11, -1.91e-14, 1.21e-18),
    7: (0.01, -1.03e-07, -2.57e-11, -3.3e-15, -3.44e-18),
    9: (0.01, -3.12e-06, 2.05e-09, -6.59e-13, 2.04e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.104, 1.491),  # 1
    (-411.953, 122.0, None),
    (66.806, 24.907, 1.491),
    (-3282.491, 2.646, None),
    (3095.486, 7.0, 1.589),  # 5
    (175.703, 0.411, None),
    (106.541, 18.0, 1.491),
    (-185.143, 53.346, None),
    (-45.471, 2.0, 1.491),
    (INF, 2.067688, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-4")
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
