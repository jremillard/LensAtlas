"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.9531e-05, -2.2893e-08, -3.1238e-11, -1.3391e-12),
    8: (0.0, -1.0729e-05, -1.7182e-09, -4.2631e-11, 2.1423e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (27.6535, 9.7427, 1.64),  # 1
    (89.7825, 2.8571, None),
    (-138.2979, 4.2433, 1.80518),
    (77.3393, 4.6803, None),
    (85.9732, 9.5377, 1.62606),  # 5
    (-76.1224, 15.5705, None),
    (-20.0695, 4.9491, 1.4645),
    (-39.3516, 45.23621, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4443069A/embodiment-6")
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
