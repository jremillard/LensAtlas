"""Projection lens, 8 elements, 5.415 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9  # not given in the patent
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.8482, 8.54953e-06, -8.3976e-09, 4.93371e-12, -9.50487e-16),
    2: (-3.17949, 3.86429e-05, -2.9174e-08, 1.82533e-11, -1.17903e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (105.9039, 5.937, 1.49),  # 1
    (21.5083, 22.0921, None),
    (-80.9394, 2.6187, 1.74),
    (21.0825, 34.5463, None),
    (-87.7244, 6.1521, 1.7),  # 5
    (-47.5152, 49.0131, None),
    (34.1179, 5.2598, 1.66),
    (254.6714, 32.0888, None),
    (31.7858, 4.6021, 1.49),
    (-13.6281, 0.987, 1.81),  # 10
    (82.0294, 1.4804, None),
    (51.702, 6.9337, 1.49),
    (-27.0639, 3.8462, None),
    (96.4744, 2.9936, 1.85),
    (-56.5568, 4.4981, None),  # 15
    (INF, 10.0, 1.52),
    (INF, 3.0, None),
    (INF, 3.0, 1.49),
    (INF, 0.48, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7505209B2/table-7")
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
