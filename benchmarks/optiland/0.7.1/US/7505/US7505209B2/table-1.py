"""Projection lens, 9 elements, 5.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.7669, 2.23926e-05, -2.4159e-08, 1.53738e-11, -4.57973e-15),
    2: (-10.0254, 4.71049e-05, 4.4933e-08, -8.23393e-12, 1.82609e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (117.6608, 4.0, 1.52),  # 1
    (35.6956, 9.6716, None),
    (31.5627, 3.24, 1.65),
    (15.7686, 11.1842, None),
    (-180.6161, 2.73, 1.59),  # 5
    (20.6557, 54.5687, None),
    (45.8669, 3.71, 1.72),
    (-194.5185, 31.3991, None),
    (42.9152, 5.78, 1.49),
    (-12.6281, 1.24, 1.81),  # 10
    (56.9428, 1.0481, None),
    (30.97, 5.06, 1.69),
    (-30.97, 2.1069, None),
    (23.3646, 1.21, 1.76),
    (11.2029, 7.56, 1.5),  # 15
    (-41.314, 4.5, None),
    (INF, 10.0, 1.52),
    (INF, 3.0, None),
    (INF, 3.0, 1.49),
    (INF, 0.48, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7505209B2/table-1")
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
