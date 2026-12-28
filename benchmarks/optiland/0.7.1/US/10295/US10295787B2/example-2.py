"""US10295787B2/example-2: wide-angle lens, 3 elements, 1.6 mm, f/1.98. Optiland 0.7.1.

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
EPD = 1.6 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.13, 0.6, (1.72916, 54.68)),  # 1
    (4.157, 3.95, None),
    (100.0, 3.67, (1.61441, 25.11)),
    (-5.008, 2.1, None),
    (INF, 0.2, None),  # 5: stop
    (2.804, 1.47, (1.5255, 55.2)),
    (-3.019, 2.01, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.4881e-03, 8.68982e-05, 0.0),
    4: (0.0, 2.16722e-03, 0.0, 0.0),
    6: (0.0, -1.48228e-02, 0.0, 0.0),
    7: (0.0, -2.3692e-03, 1.16229e-02, -3.17096e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295787B2/example-2")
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
