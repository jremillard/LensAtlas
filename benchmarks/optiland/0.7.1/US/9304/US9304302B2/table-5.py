"""Miniature camera lens, 3 elements, 2.14 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.0011, 1.83e-05, 4.38e-07),
    2: (-0.835, 0.012, 0.00053, -0.000214),
    3: (0.0, -0.00641, -0.00108, -0.000134),
    4: (0.0, -0.00564, -0.00075, 0.000332),
    6: (0.0, -0.00315, 0.0011, 0.000468),
    7: (-2.8, 0.00336, 0.000861, 0.000556),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.1, 1.0, 1.492),  # 1
    (1.405, 1.93, None),
    (5.6, 1.83, 1.583),
    (-34.0, 1.454, None),
    (INF, 0.141, None),  # 5
    (3.9, 1.5, 1.532),
    (-3.04, 0.3, None),
    (INF, 0.3, 1.517),
    (INF, 0.76, None),
    (INF, 1.22, 1.544),  # 10
    (INF, 0.18, None),
    (INF, 0.75, 1.517),
    (INF, 1.195, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304302B2/table-5")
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
