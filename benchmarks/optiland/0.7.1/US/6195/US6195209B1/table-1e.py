"""Projection lens with small lateral color for a small panel, 13.3 mm, F/3, table 1E. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 0.66  # no value depends on it
DISTANCE = 979.493  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.4193e-06, 1.6999e-08, -6.6477e-11, 2.8634e-14, -6.2845e-18, 2.344e-19),
    2: (-0.87623, 2.5202e-05, -1.8176e-08, 1.6793e-09, -5.9882e-12, -8.5168e-15, 5.7833e-17),
    13: (0.0, 1.2319e-05, 1.7274e-08, -1.3959e-10, 6.8649e-13, -1.5802e-15, 1.645e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.8525, 3.32, 1.49174),  # 1
    (11.5697, 19.57361, None),
    (-50.1666, 1.66, 1.7725),
    (25.1662, 5.395, 1.68893),
    (-32.4216, 16.81906, None),  # 5
    (INF, 17.81341, None),
    (2898.289, 7.885, 1.43875),
    (-17.8509, 1.66, 1.8061),
    (-44.3692, 0.415, None),
    (67.9928, 8.3, 1.43875),  # 10
    (-28.1136, 0.415, None),
    (4802.4648, 4.98, 1.49174),
    (-39.5799, 13.18499, None),
    (INF, 30.0, 1.5168),
    (INF, 2.75, 1.45846),  # 15
    (INF, 5.02004, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6195209B1/table-1e")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
