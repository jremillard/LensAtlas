"""Symmetric wide-angle copying lens, 140 mm F/9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.7343e-08, -5.6912e-12, -8.7898e-15, 1.07e-16, 0.0),
    2: (0.0, 1.5866e-18, 4.7804e-19, 6.5249e-20, 4.625e-17, 2.0345e-19),
    16: (0.0, -1.5866e-18, -4.7804e-19, -6.5249e-20, -4.625e-17, -2.0345e-19),
    17: (0.0, 3.7343e-08, 5.6912e-12, 8.7898e-15, -1.07e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-328.14, 2.337, 1.59551),  # 1
    (268.643, 1.402, None),
    (30.67, 7.166, 1.765),
    (57.481, 1.96, None),
    (39.596, 2.325, 1.683),  # 5
    (23.039, 2.914, None),
    (60.356, 3.476, 1.717),
    (129.525, 4.91, None),
    (INF, 4.91, None),
    (-129.525, 3.476, 1.717),  # 10
    (-60.356, 2.914, None),
    (-23.039, 2.325, 1.683),
    (-39.596, 1.96, None),
    (-57.481, 7.166, 1.765),
    (-30.67, 1.402, None),  # 15
    (-268.643, 2.337, 1.59551),
    (328.14, 255.41, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4981344A/example-2")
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
