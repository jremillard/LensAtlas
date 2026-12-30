"""Projection lens for a television tube, 102.4 mm, F/1.13. Optiland 0.7.1.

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
    2: (1.326, 9.67e-08, -3.72e-13, 4.35e-16, 8.75e-20),
    4: (0.01, 2.86e-07, 1.14e-10, -2.41e-14, 6.75e-18),
    8: (0.01, 6.6e-07, 1.64e-10, -3.32e-14, 3.27e-17),
    9: (0.01, -8.94e-07, -9.03e-10, 2.01e-12, -1.16e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (283.22, 9.104, 1.491),  # 1
    (665.151, 122.0, None),
    (64.748, 16.052, 1.491),
    (167.811, 6.168, None),
    (93.902, 19.654, 1.516),  # 5
    (-339.234, 24.306, None),
    (INF, 5.0, 1.491),
    (4920.555, 27.314, None),
    (-46.061, 2.0, 1.491),
    (INF, 4.983817, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4697892A/table-8")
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
