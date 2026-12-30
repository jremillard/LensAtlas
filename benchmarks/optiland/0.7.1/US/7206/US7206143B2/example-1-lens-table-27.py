"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (7.1381, 0.0040034, -0.014903, 0.0064131),
    5: (0.0, 0.0083982, -0.0038234, -0.0073744),
    6: (0.0, 0.081884, 0.016154, -0.011018),
    7: (-1.0079, 0.011127, 0.0096565, 0.0011138),
    8: (-1.5841, -0.043508, 0.0048152, -0.00021719),
    9: (-3.3708, -0.031495, 0.0023335, -8.7619e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (2.8364, 0.9028, 1.52542),
    (-8.3419, 0.3425, None),
    (-4.3919, 0.6, 1.58423),
    (18.5501, 0.5093, None),  # 5
    (-1.905, 0.7767, 1.52542),
    (-1.5007, 0.2, None),
    (1.9964, 0.909, 1.52542),
    (1.7159, 2.3097, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-1-lens-table-27")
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
