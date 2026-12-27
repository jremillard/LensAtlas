"""US8941930B2/example-3: miniature camera lens, 3 elements, 1.5 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.5 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.949, 0.395, (1.5351, 56.1)),  # 1: stop
    (-39.146, 0.246, None),
    (-0.653, 0.242, (1.5351, 56.1)),
    (-0.727, 0.144, None),
    (0.777, 0.489, (1.5351, 56.1)),  # 5
    (0.618, 0.19, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.83, 1.732e+00, -9.682e+00, 1.93e+01, 6.887e+01, -2.415e+02, 0.0, 0.0),
    2: (0.0, -3.94e-01, 1.553e+00, -4.154e+01, 1.418e+02, -1.844e+02, 0.0, 0.0),
    3: (-3.111, -1.856e-01, -3.083e+01, 3.817e+02, -2.283e+03, 8.087e+03, -1.621e+04, 1.263e+04),
    4: (0.0, -1.871e+00, 1.528e+01, -6.316e+01, 2.572e+02, -3.233e+02, -2.418e+02, 2.873e+02),
    5: (-19.51, -7.88e-01, 2.417e+00, -4.829e+00, 5.373e+00, -1.829e+00, -9.789e-01, 0.0),
    6: (-5.455, -5.256e-01, 9.534e-01, -1.069e+00, 2.983e-01, 4.627e-01, -3.888e-01, 7.672e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941930B2/example-3")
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
