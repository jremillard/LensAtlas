"""US10295787B2/example-6: wide-angle lens, 4 elements, 0.7 mm, f/5.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -15.0
STOP = 5
EPD = 0.7 / 5.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.817, 0.9, (1.883, 40.76)),  # 1
    (2.522, 3.07, None),
    (-3.438, 6.0, (1.80625, 40.91)),
    (-3.697, 1.93, None),
    (INF, 0.78, None),  # 5: stop
    (2.067, 1.79, (1.497, 81.54)),
    (-0.86, 0.5, (1.80625, 40.91)),
    (-1.438, 0.2, None),
    (INF, 1.2, (1.51633, 64.14)),
    (INF, 0.5, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 2.60187e-02, -5.07766e-03, 3.76355e-04),
    4: (-8.856, -1.6191e-02, 2.66712e-03, -1.96497e-04),
    6: (0.0, 8.72028e-02, -1.45021e-03, 5.65187e-02),
    8: (-0.613, 1.20896e-01, -5.03443e-02, 1.92782e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10295787B2/example-6")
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
