"""US12554107B2/table-3: wide-angle lens, 7 elements, 2.88 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 2.88 / 1.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.208, 1.0, (1.8348, 42.73)),  # 1
    (4.564, 4.996, None),
    (-10.135, 0.672, (1.5923, 68.53)),
    (5.175, 1.035, None),
    (15.923, 2.9, (1.9537, 32.32)),  # 5
    (-15.923, 1.819, None),
    (13.503, 2.167, (1.697, 55.53)),
    (-8.47, -0.055, None),
    (INF, 0.311, None),  # 9: stop
    (14.391, 3.112, (1.593, 68.53)),  # 10
    (-3.604, 1.333, (1.7612, 26.61)),
    (8.599, 1.144, None),
    (9.826, 2.614, (1.613, 60.61)),
    (-6.251, 0.15, None),
    (INF, 0.4, (1.517, 64.21)),  # 15
    (INF, 3.766, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-3.876, -6.58e-04, 8.8e-05, -6.025e-06, 5.725e-07, -1.155e-08),
    14: (-0.786, 3.807e-04, -4.523e-05, 1.425e-05, -1.292e-06, 5.492e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12554107B2/table-3")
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
