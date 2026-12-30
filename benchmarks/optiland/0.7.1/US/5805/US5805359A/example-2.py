"""Camera lens, 8 elements, 28.25 mm, f/2.83. Optiland 0.7.1.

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
    4: (0.0, 3.5387e-06, 1.5947e-08, 1.397e-11, -2.0336e-13),
    14: (0.0818, -4.1008e-05, 6.1779e-07, -5.7324e-09, 2.24e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (71.8061, 1.85, 1.48749),  # 1
    (16.8902, 3.578, None),
    (24.6507, 5.296, 1.84666),
    (25.6113, 5.443, None),
    (20.1463, 5.645, 1.80518),  # 5
    (9.7186, 5.253, 1.56965),
    (-48.8544, 0.515, None),
    (INF, 1.714, None),
    (-19.9631, 2.2, 1.60323),
    (18.6011, 4.544, 1.7725),  # 10
    (-24.3183, 4.349, None),
    (261.7147, 2.898, 1.6968),
    (-34.6477, 11.664, None),
    (-13.5483, 0.9, 1.48749),
    (-70.3472, 9.783881, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805359A/example-2")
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
