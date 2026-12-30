"""Camera lens, 8 elements, 28.25 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.6049e-05, -1.5919e-07, 2.0286e-10, -3.4506e-12),
    13: (1.8226, -7.4032e-05, 1.6831e-07, -1.9821e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (140.9251, 10.04, 1.48749),  # 1
    (19.3851, 3.175, None),
    (29.6952, 2.0, 1.741),
    (63.4375, 6.529, None),
    (63.0315, 4.28, 1.7725),  # 5
    (-15.6267, 0.8, 1.58215),
    (57.725, 1.372, None),
    (INF, 1.475, None),
    (123.0481, 2.524, 1.62364),
    (16.4456, 4.405, 1.7725),  # 10
    (-19.3728, 2.2, 1.84666),
    (-31.8861, 11.576, None),
    (-23.4321, 3.073, 1.48749),
    (-961.46, 9.958927, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-9")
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
