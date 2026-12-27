"""US9001439B2/example-2: wide-angle lens, 4 elements, 3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.0, 0.893, (1.544, 55.5)),  # 1
    (6.386, 2.608, None),
    (-3.553, 0.704, (1.636, 23.9)),
    (-2.919, 0.097, None),
    (16.822, 1.314, (1.636, 23.9)),  # 5
    (-34.079, 0.75, None),
    (INF, 0.63, None),  # 7: stop
    (5.272, 0.998, (1.544, 55.5)),
    (-3.897, 3.021, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -8.666e-05, 1.504e-05, 1.574e-07, -8.51e-10, 0.0),
    2: (-1.0, 4.166e-03, 2.556e-03, -4.986e-04, 8.632e-05, 6.831e-10),
    3: (-1.0, -2.552e-03, 1.391e-04, 0.0, 0.0, 0.0),
    4: (-1.0, 1.052e-02, 3.65e-03, 0.0, 0.0, 0.0),
    5: (-1.0, 1.341e-02, 1.219e-02, 0.0, 0.0, 0.0),
    6: (-43.26, -5.766e-03, 2.322e-02, 0.0, 0.0, 0.0),
    8: (-1.0, -2.203e-02, 1.284e-03, 0.0, 0.0, 0.0),
    9: (-1.0, -2.123e-02, -3.27e-04, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001439B2/example-2")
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
