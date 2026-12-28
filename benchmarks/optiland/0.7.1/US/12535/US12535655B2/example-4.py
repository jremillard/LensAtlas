"""US12535655B2/example-4: microscope objective, 12 elements, 143.46 mm, NA 0.037. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 10.616

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.7104e-05, 6.4543e-08, 2.3992e-09, 0.0),
    16: (0.0, 5.2267e-05, 1.4478e-06, -1.2305e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.477, 3.35, 1.43985),  # 1
    (-18.24, 0.6, 1.85902),
    (-92.668, 0.2, None),
    (8.832, 2.8, 1.53006),
    (-61.103, 3.35, None),  # 5
    (-18.197, 0.71, 1.88815),
    (4.76, 2.45, 1.59667),
    (-9.595, 0.77, None),
    (-15.158, 0.63, 1.88815),
    (4.066, 3.0, 1.67765),  # 10
    (-4.087, 0.65, 1.88815),
    (26.063, 8.76, None),
    (-15.335, 1.9, 1.70442),
    (-7.129, 1.01, 1.91137),
    (10.237, 4.24, 1.69473),  # 15
    (-23.675, 6.41, None),
    (-54.391, 5.26, 1.82017),
    (-14.565, 3.1, None),
    (INF, 0.17, 1.52626),
    (INF, 0.31285, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US12535655B2/example-4")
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
out["fg1"] = value(build(ROWS[16:18], first=17).paraxial.f2())
out["fg2"] = value(build(ROWS[12:16], first=13).paraxial.f2())
out["fg3"] = value(build(ROWS[5:12], first=6).paraxial.f2())
out["fg4"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
