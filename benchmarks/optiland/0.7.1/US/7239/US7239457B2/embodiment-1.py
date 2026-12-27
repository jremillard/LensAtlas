"""US7239457B2/embodiment-1: camera lens, 5 elements, 3.88 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.88 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (300.0, 0.8, (1.768, 49.2)),  # 1: stop
    (3.777, 2.9, None),
    (INF, 6.2, (1.7174, 29.5)),
    (INF, 0.45, None),
    (11.5, 1.8, (1.7408, 27.8)),  # 5
    (-32.53, 2.5, None),
    (13.88, 3.0, (1.7292, 54.7)),
    (-3.76, 0.75, (1.8052, 25.5)),
    (-20.52, 4.39, None),
    (41.95, 2.5, (1.5891, 61.3)),  # 10
    (-10.0, 1.5, None),
    (INF, 1.5, (1.5168, 64.2)),
    (INF, 1.622387, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.76, -2.48e-04, 2.7012e-05, -8.5921e-07, 2.2143e-09),
    11: (0.0, 2.162e-03, -3.3166e-05, 4.5364e-06, -7.5193e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7239457B2/embodiment-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
