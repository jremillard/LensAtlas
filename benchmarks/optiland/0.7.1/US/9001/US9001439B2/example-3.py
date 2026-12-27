"""US9001439B2/example-3: wide-angle lens, 4 elements, 3.02 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.02 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-248.85, 0.8, (1.544, 55.5)),  # 1
    (25.0, 2.848, None),
    (-3.93, 1.158, (1.636, 23.9)),
    (-3.239, 0.097, None),
    (18.267, 1.057, (1.536, 23.9)),  # 5
    (-33.373, 0.419, None),
    (INF, 0.63, None),  # 7: stop
    (6.93, 0.998, (1.544, 55.5)),
    (-3.312, 2.839, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -1.289e-04, 1.462e-05, -1.105e-07, -8.51e-10, 0.0),
    2: (-1.0, 3.253e-03, -6.48e-05, -6.984e-06, 2.641e-06, 6.831e-10),
    3: (-1.0, 1.68e-03, 1.677e-03, 0.0, 0.0, 0.0),
    4: (-1.0, 1.6e-02, 5.051e-03, 0.0, 0.0, 0.0),
    5: (-1.0, 6.517e-03, 1.653e-02, 0.0, 0.0, 0.0),
    6: (-43.26, -1.276e-02, 3.172e-02, 0.0, 0.0, 0.0),
    8: (-1.0, 2.268e-03, 3.209e-04, 0.0, 0.0, 0.0),
    9: (-1.0, -2.291e-03, 3.967e-03, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001439B2/example-3")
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
