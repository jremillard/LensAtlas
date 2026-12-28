"""US9753256B2/example-10: camera lens, 6 elements, 10.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.5, 1.30006, (1.5891, 61.1)),  # 1
    (5.6904, 1.70676, None),
    (9.4726, 2.50004, (1.5154, 60.8)),
    (-19.2557, 0.20001, None),
    (6.2584, 2.64972, (1.883, 40.8)),  # 5
    (15.1671, 0.62167, None),
    (INF, 0.30029, None),  # 7: stop
    (-104.8557, 0.7002, (1.9229, 18.9)),
    (4.9025, 1.00333, None),
    (-13.0052, 2.50732, (1.816, 46.6)),  # 10
    (-7.2984, 0.2001, None),
    (7.6082, 2.3, (1.618, 63.3)),
    (-208.1164, 5.40622, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-1.7376609, -1.7902978e-03, 1.7131125e-03, -5.9608603e-04, -3.0012262e-04, 4.6972344e-04, -2.2700314e-04, 4.9658469e-05, -4.2290159e-06),
    4: (-3.6077879, -5.9373974e-04, -2.6101005e-05, -9.0765188e-04, 1.0880323e-03, -6.2474546e-04, 1.771281e-04, -2.4032274e-05, 1.123569e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753256B2/example-10")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
