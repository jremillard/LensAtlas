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
    7: (0.0, -3.3701e-06, 2.1986e-10, 1.5898e-12, -1.9714e-15, -6.4675e-20),
    9: (0.0, 3.2305e-06, -9.5353e-09, 3.9815e-11, -5.156e-14, 7.3964e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (40.002, 11.55, 1.713),  # 1
    (73.989, 7.35, None),
    (-112.095, 4.47, 1.84666),
    (297.669, 8.0, None),
    (56.236, 11.01, 1.6968),  # 5
    (-99.544, 0.5, None),
    (-880.033, 5.03, 1.4914),
    (170.388, 25.55, None),
    (-24.063, 3.82, 1.4914),
    (-75.136, 0.5, None),  # 10
    (-220.365, 7.04, 1.7725),
    (-100.639, 26.51965, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4787721A/embodiment-15")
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
