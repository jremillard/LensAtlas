"""US10627604B2/example-6: wide-angle lens, 5 elements, 2.64 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.64 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-43.251, 0.4, (1.5348, 55.7)),  # 1
    (3.136, 1.167, None),
    (7.34, 0.4, (1.5348, 55.7)),
    (4.395, 3.585, None),
    (8.097, 4.02, (1.5348, 55.7)),  # 5
    (-2.174, -0.386, None),
    (INF, 0.854, None),  # 7: stop
    (-134.118, 1.083, (1.5348, 55.7)),
    (-2.633, 0.098, None),
    (-3.823, 0.299, (1.6503, 21.5)),  # 10
    (6.239, 0.577, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 3.615, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-397.8, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.1951, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.896, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.7103, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -4.33e-03, -9.398e-04, 1.451e-04, -1.803e-05, 0.0, 0.0, 0.0),
    6: (-3.609, 1.739e-02, -1.08e-02, 2.558e-03, -2.113e-04, 0.0, 0.0, 0.0),
    8: (0.0, 6.921e-02, -2.678e-02, 1.385e-03, 3.062e-03, -7.957e-04, -2.427e-04, 7.871e-05),
    9: (-14.6, -6.612e-02, 4.812e-02, -2.804e-02, 8.764e-03, -9.62e-04, -2.261e-04, 5.85e-05),
    10: (0.0, -8.44e-03, 2.211e-02, -1.035e-02, -6.132e-04, 1.625e-03, -3.237e-04, 1.332e-05),
    11: (0.0, -6.72e-03, 2.356e-02, -1.278e-02, 2.215e-03, 3.796e-04, -1.03e-04, -6.187e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10627604B2/example-6")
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
