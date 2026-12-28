"""US10295787B2/example-4: wide-angle lens, 3 elements, 1.6 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -6.0
STOP = 5
EPD = 1.6 / 2.02

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.0, 0.6, (1.72916, 54.68)),  # 1
    (3.861, 4.2, None),
    (100.0, 3.54, (1.61441, 25.11)),
    (-4.832, 0.84, None),
    (INF, 0.23, None),  # 5: stop
    (2.957, 1.4, (1.5255, 55.2)),
    (-3.507, 2.19, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.79504e-03, -2.53082e-04, 5.99797e-06),
    4: (0.0, 4.91152e-04, 0.0, 0.0),
    6: (0.0, -1.47147e-02, 0.0, 0.0),
    7: (0.0, -4.28159e-03, 5.65197e-03, -2.36983e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295787B2/example-4")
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
