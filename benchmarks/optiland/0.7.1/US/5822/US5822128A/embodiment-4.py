"""Projection lens, 4 elements, 22.92 mm, f/3.94. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.5007e-06, 5.5734e-09, 1.063e-12),
    2: (0.0, -6.9564e-06, -3.0522e-08, 5.3668e-11),
    3: (0.0, -4.5268e-06, 2.9586e-09, -1.1358e-12),
    4: (0.0, 3.5393e-06, 1.5225e-09, 1.3111e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (177.2329, 2.0, 1.49084),  # 1
    (19.4837, 80.0716, None),
    (43.5208, 17.0, 1.49084),
    (-37.7998, 10.0, None),
    (116.2438, 1.5, 1.805189),  # 5
    (23.9601, 17.0, 1.58913),
    (-261.1596, 41.1382, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5822128A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
