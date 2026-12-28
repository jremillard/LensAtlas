"""US10488635B2/example-2: wide-angle lens, 3 elements, 0.67 mm, f/3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -1.433
STOP = 5
EPD = 0.67 / 3.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.457, 0.3, (1.883, 40.76)),  # 1
    (1.812, 1.34, None),
    (2.076, 2.02, (1.61441, 25.11)),
    (-45.362, 0.69, None),
    (INF, 0.1, None),  # 5: stop
    (0.81, 1.1, (1.5255, 55.2)),
    (-0.676, 0.05, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.81846e-03, -2.04754e-02, -2.01513e-03),
    4: (0.0, -9.55477e-02, 2.17816e-02, 0.0),
    6: (0.0, -4.10206e-01, 5.88124e-01, 0.0),
    7: (0.0, 2.22004e+00, -8.19123e+00, 1.70592e+01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10488635B2/example-2")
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
