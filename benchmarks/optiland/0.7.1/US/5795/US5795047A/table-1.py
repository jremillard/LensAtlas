"""Projection lens with a very long back focus, 78.249 mm, F/4. Optiland 0.7.1.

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
DISTANCE = 3049.87  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-12.8992, 1.04258e-06, -4.2778e-10, 1.23588e-13, -1.75548e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (228.85, 3.0, 1.51825),  # 1
    (83.272, 10.0, None),
    (INF, 3.0, 1.59143),
    (115.783, 37.95, None),
    (218.215, 12.0, 1.79191),  # 5
    (-109.514, 2.5, 1.59143),
    (102.749, 129.06, None),
    (-147.581, 2.0, 1.79191),
    (692.813, 8.5, 1.51825),
    (-133.83, 0.34, None),  # 10
    (-951.828, 6.7, 1.51825),
    (-161.222, 0.2, None),
    (206.687, 7.4, 1.51825),
    (-249.13, 237.0, None),
    (108.262, 12.0, 1.49383),  # 15
    (INF, 0.2, 1.4),
    (INF, 2.0, 1.51825),
    (INF, 109.0, 1.4415),
    (INF, 2.0, 1.51825),
    (INF, 12.0, None),  # 20
    (INF, 2.2, 1.51825),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5795047A/table-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
