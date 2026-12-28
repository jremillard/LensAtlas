"""US12535655B2/example-3: microscope objective, 12 elements, 143.45 mm, NA 0.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 11.476

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.8685e-05, -3.7086e-07, 8.1766e-10, 0.0),
    5: (0.0, 0.00018132, -8.5952e-07, 3.0572e-09, 0.0),
    15: (0.0, -1.4826e-05, 1.7563e-06, -1.2432e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.34, 4.0, 1.43985),  # 1
    (-26.569, 1.2, 1.8976),
    (53.885, 0.2, None),
    (8.621, 3.35, 1.58547),
    (-33.797, 2.8, None),  # 5
    (-18.609, 0.8, 1.88815),
    (4.75, 3.2, 1.59667),
    (-8.398, 0.2, None),
    (-14.755, 0.7, 1.88815),
    (3.963, 3.7, 1.67765),  # 10
    (-3.684, 0.7, 1.88815),
    (-488.869, 7.81, None),
    (-19.587, 1.1, 1.83945),
    (8.144, 1.74, 1.69473),
    (16.17, 7.01, None),  # 15
    (-60.759, 4.1, 1.49846),
    (-13.858, 0.2, None),
    (-33.534, 3.3, 1.82017),
    (-16.243, 3.1, None),
    (INF, 0.17, 1.52626),  # 20
    (INF, 0.42585, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US12535655B2/example-3")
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
