"""Projection lens for a television tube, 126.9 mm, F/1.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1430.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.91619e-07, -6.66213e-12, -7.09157e-15, 1.02134e-18),
    10: (0.0, 2.3315e-07, -3.25427e-10, 1.47427e-13, -3.56388e-17),
    11: (-1.0, -7.07972e-07, -8.67162e-11, 9.00252e-14, -2.49813e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (97.921, 24.0, 1.62287),  # 1
    (1108.16, 0.2, None),
    (135.649, 15.0, 1.49311),
    (-1474.68, 4.0, 1.59628),
    (108.117, 54.0, None),  # 5
    (139.705, 26.0, 1.62287),
    (-113.316, 4.5, 1.65285),
    (-258.459, 6.0, None),
    (229.964, 7.0, 1.49311),
    (299.996, 33.0, None),  # 10
    (-55.364, 6.0, 1.49311),
    (INF, 0.0, None),
    (INF, 5.8, 1.41),
    (INF, 15.0, 1.51872),
    (-2350.0, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770513A/embodiment-8")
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
