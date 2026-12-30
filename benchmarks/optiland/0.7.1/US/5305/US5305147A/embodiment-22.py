"""Eyepiece, 4 elements, 1 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 1.0378, -115.94, 6571.4, -108690.0),
    8: (0.0, -1.9306, -27.782, 867.51, -11425.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1092, 1.51633),  # 1
    (INF, 0.0328, None),
    (INF, 0.0546, None),
    (0.5458, 0.2566, 1.83481),
    (1.2445, 0.1172, None),  # 5
    (-3.5415, 0.2511, 1.78472),
    (0.4498, 0.2346, None),
    (0.5075, 0.0601, 1.5927),
    (0.3057, 0.3166, 1.7725),
    (-2.758, 0.2293, None),  # 10
    (INF, 0.1092, 1.51633),
    (INF, 0.109265, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5305147A/embodiment-22")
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
