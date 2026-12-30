"""Compact projection television lens of three lenses, 105.591 mm F/1.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.00822051, -2.97488e-07, 3.1972e-11, -1.96955e-14, 3.76861e-18),
    2: (0.0, 1.67317e-07, 4.0903e-11, 9.18299e-15, 2.4862e-18),
    5: (-0.142426, -1.04799e-05, 4.09255e-09, 2.76216e-12, -2.00208e-15),
    6: (0.0, -7.66911e-06, 3.85597e-09, -7.76261e-13, -3.21834e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (67.595, 23.0, 1.49383),  # 1
    (755.259, 50.03, None),
    (194.743, 11.0, 1.59143),
    (-153.513, 39.88, None),
    (-58.399, 4.0, 1.49383),  # 5
    (211.964, 11.67, None),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-1")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
