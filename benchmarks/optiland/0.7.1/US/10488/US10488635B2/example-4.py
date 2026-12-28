"""US10488635B2/example-4: wide-angle lens, 3 elements, 0.66 mm, f/3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -1.509
STOP = 5
EPD = 0.66 / 3.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.61, 0.3, (1.883, 40.76)),  # 1
    (1.722, 1.37, None),
    (2.034, 2.0, (1.61441, 25.11)),
    (-66.148, 0.69, None),
    (INF, 0.1, None),  # 5: stop
    (0.804, 1.1, (1.52542, 55.78)),
    (-0.68, 0.05, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.061, -4.38879e-03, 2.15203e-03, 0.0),
    3: (0.0, 1.14398e-02, -1.99268e-02, -1.87863e-03),
    4: (0.0, -9.72838e-02, 2.19605e-02, 0.0),
    6: (0.0, -3.775e-01, 3.96953e-01, 0.0),
    7: (0.0, 2.23131e+00, -8.18718e+00, 1.70915e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10488635B2/example-4")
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
