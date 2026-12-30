"""Camera lens, 5 elements, 100 mm, f/1.9. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.5889e-06, 4.0665e-10, -7.8674e-13, -1.4663e-16, 4.3834e-20),
    10: (0.0, -4.2819e-07, -1.5018e-09, 5.7165e-13, -5.8685e-16, -2.0779e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (45.222, 9.71, 1.6968),  # 1
    (119.891, 6.5, None),
    (-97.267, 4.5, 1.84666),
    (-2012.679, 11.0, None),
    (104.358, 11.0, 1.6968),  # 5
    (-97.151, 0.5, None),
    (450.635, 5.0, 1.4914),
    (248.754, 30.0, None),
    (-28.02, 5.6, 1.4914),
    (-69.03, 26.49528, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-20")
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
