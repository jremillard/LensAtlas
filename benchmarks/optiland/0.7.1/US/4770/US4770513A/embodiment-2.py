"""Projection lens for a television tube, 149.4 mm, F/1.2. Optiland 0.7.1.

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
DISTANCE = 1802.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.915e-08, -9.904e-12, 1.74e-15, -2e-19),
    7: (0.0, 2.645e-07, -1.476e-10, 7.985e-14, -1.731e-17),
    8: (-1.0, 3.326e-07, -7.211e-10, 2.712e-13, -4.693e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (147.614, 17.5, 1.49311),  # 1
    (1238.391, 100.0, None),
    (139.32, 24.0, 1.62287),
    (-139.32, 6.0, 1.6241),
    (-331.819, 22.3, None),  # 5
    (116.134, 9.0, 1.49311),
    (102.423, 44.0, None),
    (-64.983, 7.0, 1.49311),
    (INF, 0.0, None),
    (INF, 15.0, 1.41),  # 10
    (INF, 7.1, 1.51872),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4770513A/embodiment-2")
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
