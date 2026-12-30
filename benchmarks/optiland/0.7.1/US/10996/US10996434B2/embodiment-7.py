"""Miniature camera lens, 3 elements, 4.27 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1912, 0.010754, -0.053431, 0.26513, -0.64481, 0.90158, -0.6531, 0.19753, 0.0, 0.0),
    2: (8.0385, 0.0036844, -2.8255e-05, -0.056475, 0.17004, -0.23734, 0.11978, -0.0083061, 0.0, 0.0),
    4: (-65.162, -0.22816, -2.324, 36.583, -359.51, 2156.3, -8104.2, 18472.0, -23307.0, 12441.0),
    5: (-8.91, 0.10828, 0.82726, -11.992, 98.413, -495.26, 1558.9, -2999.0, 3228.5, -1491.4),
    6: (-99.0, -0.36045, 0.94189, -2.3712, 4.6287, -6.05, 5.0582, -2.5606, 0.70858, -0.081904),
    7: (-99.0, -0.24676, 0.56355, -2.0539, 4.9716, -7.9696, 8.2582, -5.3014, 1.9039, -0.29015),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.0763, 0.7086, 1.528),  # 1
    (3.527, 0.2267, None),
    (INF, 0.6224, None),
    (-3.6803, 0.24, 1.622),
    (6.7417, 0.636, None),  # 5
    (-3.7348, 0.3489, 1.528),
    (-12.3958, 0.3373, None),
    (INF, 0.21, 1.517),
    (INF, 0.4057, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10996434B2/embodiment-7")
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
