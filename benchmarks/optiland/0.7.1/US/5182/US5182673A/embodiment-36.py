"""Zoom lens, 10 elements, 36.003 to 101.943 mm, f/2.63 to 5.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (26.289, 7.146793),
    2: (10.295, 17.54439),
    3: (0.8, 35.02174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.275641, -4.13955e-06, -9.53295e-09, -1.51828e-10, 5.09109e-13),
    16: (0.099137, 1.17216e-05, 2.32882e-07, -2.17807e-09, 1.49342e-11),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-92.491, 1.2, 1.835),  # 1
        (32.78, 2.229, None),
        (36.945, 3.873, 1.84666),
        (125.708, d4, None),
        (20.837, 6.449, 1.60342),  # 5
        (-675.014, 0.1, None),
        (20.323, 5.929, 1.56732),
        (-316.249, 0.614, None),
        (-77.437, 0.8, 1.84666),
        (13.506, 4.006, 1.48749),  # 10
        (-257.928, 1.64, None),
        (INF, 7.487, None),
        (66.743, 5.615, 1.69895),
        (-12.854, 1.0, 1.835),
        (-96.787, 8.929, None),  # 15
        (-14.214, 1.2, 1.755),
        (-232.465, 3.172, 1.84666),
        (-47.177, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-36")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
