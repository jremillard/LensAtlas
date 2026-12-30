"""Endoscope objective, 7 elements, 4.052 mm, f/5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (12.527, 0.0056565, 0.00010635, -4.5497e-06),
    2: (1.4332, 0.018488, -0.0019301, 0.00089778),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (11.2566, 0.7, 1.883),  # 1
    (3.1139, 3.6659, None),
    (-10.8451, 3.0, 1.697),
    (5.405, 3.0, 1.6727),
    (-5.405, 0.5, None),  # 5
    (INF, 1.0, 1.51633),
    (INF, 1.3, None),
    (15.344, 1.4, 1.53256),
    (-3.59, 0.5, 1.84666),
    (-6.018, 0.1, None),  # 10
    (7.054, 1.6, 1.72916),
    (-7.054, 0.5, 1.72825),
    (4.863, 1.8, None),
    (INF, 3.5, 1.54869),
    (INF, 7.718, 1.695),  # 15
    (INF, 0.002, None),
    (INF, 1.082, 1.695),
    (INF, -1.357002, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4976524A/embodiment-2")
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
