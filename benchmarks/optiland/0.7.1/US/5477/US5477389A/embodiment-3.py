"""Wide-angle lens, 8 elements, 3.8 mm, f/0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -0.00017567, -2.7089e-07, 2.3902e-09, -4.5358e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (20.228, 2.0, 1.7725),  # 1
    (8.908, 4.58, None),
    (40.882, 1.81, 1.83481),
    (9.658, 3.06, None),
    (-28.84, 1.11, 1.7859),  # 5
    (11.789, 6.85, 1.84666),
    (-25.73, 15.0, None),
    (-48.379, 5.15, 1.6691),
    (-12.528, 0.1, None),
    (98.265, 1.5, 1.84666),  # 10
    (11.475, 8.9, 1.6968),
    (-32.134, 3.24, None),
    (72.065, 4.81, 1.804),
    (-22.404, 5.84, None),
    (INF, 6.0, 1.49782),  # 15
    (INF, 0.001101, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477389A/embodiment-3")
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
