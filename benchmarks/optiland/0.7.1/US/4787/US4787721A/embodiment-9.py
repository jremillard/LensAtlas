"""Camera lens, 6 elements, 100 mm, f/1.9. Optiland 0.7.1.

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
    3: (0.0, -2.7446e-06, 1.7177e-09, -8.5908e-12, 1.3103e-14, -7.3939e-18),
    9: (0.0, 1.5781e-07, 3.9918e-09, 1.2694e-11, -5.1672e-14, 7.3965e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (39.834, 10.99, 1.60311),  # 1
    (84.827, 3.88, None),
    (164.897, 4.49, 1.4914),
    (106.272, 4.49, None),
    (-163.359, 4.49, 1.84666),  # 5
    (149.525, 3.99, None),
    (78.408, 13.16, 1.7725),
    (-80.748, 29.68, None),
    (-25.864, 3.82, 1.4914),
    (-100.347, 0.5, None),  # 10
    (-200.546, 7.04, 1.781),
    (-100.581, 27.55397, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-9")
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
