"""Projection lens for a television tube, 67.85 mm, F/1.12. Optiland 0.7.1.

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
    1: (0.01, -6.69e-07, 2.24e-10, -1.22e-13, 2.21e-17),
    4: (0.01, 1.49e-06, 1.45e-09, -1.03e-12, 6.35e-16),
    7: (0.01, -6.44e-06, 2.79e-08, -5.91e-11, 5.09e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (117.348, 8.949, 1.491),  # 1
    (222.782, 41.17, None),
    (39.868, 18.411, 1.491),
    (-6694.091, 15.673, None),
    (260.93, 6.679, 1.658),  # 5
    (-106.871, 18.466, None),
    (-27.668, 2.0, 1.491),
    (INF, 8.834322, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4707084A/table-3")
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
