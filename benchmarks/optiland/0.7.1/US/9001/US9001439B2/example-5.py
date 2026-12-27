"""US9001439B2/example-5: wide-angle lens, 4 elements, 3.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.3 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-248.85, 0.893, (1.544, 55.5)),  # 1
    (115.367, 2.814, None),
    (-16.119, 1.155, (1.636, 23.9)),
    (-8.116, 0.097, None),
    (-63.307, 1.05, (1.636, 23.9)),  # 5
    (-9.562, 0.42, None),
    (INF, 0.63, None),  # 7: stop
    (7.276, 0.998, (1.544, 55.5)),
    (-3.238, 2.741, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -2.576e-04, 1.094e-05, -6.006e-08, -8.51e-10, 0.0),
    2: (-1.0, 4.09e-03, -6.675e-05, -8.552e-07, 2.301e-06, 6.831e-10),
    3: (-1.0, 1.67e-03, -2.059e-04, 0.0, 0.0, 0.0),
    4: (-1.0, 8.602e-03, 8.25e-03, 0.0, 0.0, 0.0),
    5: (-1.0, 1.921e-02, 1.172e-02, 0.0, 0.0, 0.0),
    6: (-43.26, 1.169e-02, 2.427e-03, 0.0, 0.0, 0.0),
    8: (-1.0, -1.509e-02, 4.174e-03, 0.0, 0.0, 0.0),
    9: (-1.0, -2.029e-02, 3.808e-03, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9001439B2/example-5")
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
