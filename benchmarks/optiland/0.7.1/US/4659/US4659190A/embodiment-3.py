"""Camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.9703e-07, -1.2836e-08, 2.9033e-11, -4.1649e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (31.7092, 8.7977, 1.741),  # 1
    (106.7411, 2.0528, None),
    (-388.0983, 2.9326, 1.80518),
    (69.5001, 8.4165, None),
    (123.2508, 2.6394, 1.51633),  # 5
    (44.6919, 12.0235, 1.62012),
    (-114.4013, 16.2438, None),
    (-19.0197, 3.4311, 1.49216),
    (-31.5797, 42.87573, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4659190A/embodiment-3")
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
out["f_123"] = None  # this program cannot calculate it
out["f_4"] = None  # this program cannot calculate it
print(json.dumps(out))
