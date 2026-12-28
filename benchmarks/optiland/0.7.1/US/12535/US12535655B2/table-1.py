"""US12535655B2/table-1: microscope objective, 12 elements, 143.51 mm, NA 0.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 11.4808

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.0046e-05, -2.223e-07, 1.826e-08, 0.0),
    5: (0.0, 0.00025697, -1.1691e-07, -1.5505e-08, 0.0),
    13: (0.0, 0.00018596, -3.1883e-06, 7.1835e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.571, 4.13, 1.43985),  # 1
    (-31.187, 1.2, 1.8976),
    (31.187, 0.2, None),
    (8.025, 3.35, 1.58487),
    (-30.0, 2.76, None),  # 5
    (-13.301, 0.8, 1.88815),
    (4.463, 3.25, 1.59667),
    (-8.319, 0.35, None),
    (-18.002, 0.68, 1.85646),
    (3.73, 3.66, 1.67765),  # 10
    (-3.73, 0.68, 1.79196),
    (32.773, 7.22, None),
    (-14.846, 1.1, 1.80944),
    (7.096, 2.5, 1.5343),
    (46.993, 7.0, None),  # 15
    (-56.368, 3.68, 1.6052),
    (-15.11, 0.2, None),
    (-33.577, 3.15, 1.82017),
    (-17.033, 3.3, None),
    (INF, 0.17, 1.52626),  # 20
    (INF, 0.26045, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US12535655B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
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
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[15:19], first=16).paraxial.f2())
out["fg2"] = value(build(ROWS[12:15], first=13).paraxial.f2())
out["fg3"] = value(build(ROWS[5:12], first=6).paraxial.f2())
out["fg4"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
