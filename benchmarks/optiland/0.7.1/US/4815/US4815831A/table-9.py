"""Projection television lens corrected for color, with 6 lenses, f = 121.6 mm. Optiland 0.7.1.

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
    2: (0.0, 1.3e-07, -1.22e-12, 8.4e-16, 6.5e-21),
    4: (0.0, 1.32e-07, 1.42e-11, -2.81e-15, 3.09e-19),
    9: (0.0, -9.74e-08, -5.36e-11, 5.29e-15, -1.49e-18),
    11: (0.0, -1.07e-06, 5.34e-10, -2.06e-13, 3.88e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-419.416, 8.0, 1.491),  # 1
    (-430.17, 87.073, None),
    (105.693, 22.054, 1.491),
    (-950.183, 0.2, None),
    (358.305, 5.644, 1.717),  # 5
    (111.913, 0.25, None),
    (80.145, 34.847, 1.517),
    (-222.07, 0.258, None),
    (889.003, 6.0, 1.491),
    (INF, 65.321, None),  # 10
    (-52.251, 2.352, 1.491),
    (INF, 11.88815, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-9")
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
