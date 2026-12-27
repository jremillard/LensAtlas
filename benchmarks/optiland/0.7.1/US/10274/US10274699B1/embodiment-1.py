"""US10274699B1/embodiment-1: miniature camera lens, 6 elements, 4.274 mm, f/5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.274 / 5.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.793, None),  # 1: stop
    (2.539, 0.605, (1.5297, 64.15)),
    (3.476, 0.087, None),
    (2.341, 0.405, (1.706466, 70)),
    (4.153, 0.348, None),  # 5
    (-42.369, 0.381, (1.657616, 26.25)),
    (-41.412, 0.16, None),
    (-2.709, 0.756, (1.512826, 70)),
    (-1.672, 0.114, None),
    (-4.718, 0.381, (1.625325, 25)),  # 10
    (-6.4, 0.271, None),
    (2.15, 0.733, (1.708435, 33.95)),
    (1.306, 0.645, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.619, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.1479e-01, -1.7223086e-02),
    3: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -5.8335e+00, -9.1614204e-02),
    4: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -5.4889e+00, -9.843309e-03),
    5: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.2462e+01, -4.8447741e-02),
    6: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.3459e+03, -7.7768049e-02),
    7: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.1019e+03, -2.8626384e-02),
    8: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 2.4181e+00, 1.4914821e-02),
    9: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.6229e-01, -8.3933e-04),
    10: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -2.0092e+01, 7.5977411e-02),
    11: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.5165e+01, -1.0224782e-01),
    12: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -3.0201e+01, -1.0224782e-01),
    13: (0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -8.1027e+00, -1.366457e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10274699B1/embodiment-1")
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
