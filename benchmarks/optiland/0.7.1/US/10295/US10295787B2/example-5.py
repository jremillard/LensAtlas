"""US10295787B2/example-5: wide-angle lens, 4 elements, 1.59 mm, f/1.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -4.5
STOP = 5
EPD = 1.59 / 1.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.0, 0.6, (1.72916, 54.68)),  # 1
    (4.314, 4.28, None),
    (100.0, 3.37, (1.61441, 25.11)),
    (-5.369, 0.5, None),
    (INF, 0.23, None),  # 5: stop
    (3.823, 1.6, (1.80625, 40.91)),
    (-1.512, 0.5, (1.92286, 18.9)),
    (-3.926, 1.92, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.2056e-03, -1.57519e-04, 2.06857e-05),
    4: (0.0, 1.12963e-03, 0.0, 0.0),
    6: (0.0, -1.81291e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295787B2/example-5")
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
