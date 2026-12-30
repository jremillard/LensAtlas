"""Camera lens, 7 elements, 28.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.7178, -6.3549e-05, 2.4889e-06, -8.9139e-08, 1.0759e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-22.144, 1.01, 1.56019),  # 1
    (71.703, 0.1, None),
    (13.622, 3.1, 1.78195),
    (-13.524, 1.2, 1.84666),
    (-39.852, 1.06, None),  # 5
    (INF, 2.12, None),
    (-11.682, 0.8, 1.48749),
    (25.478, 4.8, 1.834),
    (-7.529, 0.8, 1.74616),
    (-21.181, 2.51, None),  # 10
    (-10.086, 1.0, 1.65182),
    (-18.682, 18.047876, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760973A/example-3")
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
