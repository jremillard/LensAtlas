"""US10488635B2/example-1: wide-angle lens, 3 elements, 0.65 mm, f/3.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -1.419
STOP = 5
EPD = 0.65 / 3.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.0, 0.3, (1.883, 40.76)),  # 1
    (1.727, 1.13, None),
    (2.028, 2.21, (1.61441, 25.11)),
    (-21.498, 0.71, None),
    (INF, 0.1, None),  # 5: stop
    (0.797, 1.1, (1.5255, 55.2)),
    (-0.656, 0.05, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.2313e-02, -1.91427e-02, 1.4935e-03),
    4: (0.0, -6.38357e-02, 1.53933e-02, 0.0),
    6: (0.0, -4.1069e-01, 5.39893e-01, 0.0),
    7: (0.0, 2.18638e+00, -7.75462e+00, 1.82742e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10488635B2/example-1")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
