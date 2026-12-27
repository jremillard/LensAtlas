"""US8730594B2/table-2: miniature camera lens, 4 elements, 4.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.375232, 0.6450167, (1.52512, 56.2669)),  # 1: stop
    (-6.060523, 0.04, None),
    (-10.8074, 0.3, (1.61422, 25.5765)),
    (2.654898, 0.7842902, None),
    (-1.555308, 0.6924621, (1.544135, 55.9763)),  # 5
    (-1.027475, 0.0766941, None),
    (-800.0, 0.7638432, (1.52512, 56.2669)),
    (1.878875, 0.5, None),
    (INF, 0.3, (1.516798, 64.1983)),
    (INF, 0.8525338, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.64e-03, -4.013e-03, -1.0776e-01, 2.049069e-01, -2.43023e-01, 0.0, 0.0),
    2: (0.0, 1.451231e-01, -4.1024e-01, 1.419555e-01, 3.140697e-01, -4.27157e-01, 1.001246e-01, 0.0),
    3: (0.0, 2.260983e-01, -4.7153e-01, 3.222643e-01, 2.656138e-01, -6.87565e-01, 8.087303e-01, -4.44821e-01),
    4: (6.006092, 1.173338e-01, -7.9198e-02, -5.8889e-02, 4.340439e-01, -3.17682e-01, 1.784135e-01, -2.23889e-01),
    5: (0.0, -2.1877e-02, -1.67251e-01, 1.293524e-01, 6.42069e-02, -3.8812e-02, -1.70191e-01, 3.24237e-02),
    6: (-0.687831, 1.032069e-01, -1.00954e-01, 7.23282e-02, 9.9194e-03, -1.6158e-02, 0.0, 0.0),
    7: (0.0, -1.0929e-01, 8.53168e-02, -3.1043e-02, 4.4879e-03, 6.342e-04, -3.64e-04, 4.156e-05),
    8: (-12.10104, -8.6496e-02, 4.30877e-02, -1.8903e-02, 5.4503e-03, -9.49e-04, 8.892e-05, -3.63e-06),
    10: (0.1419555, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-2")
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
