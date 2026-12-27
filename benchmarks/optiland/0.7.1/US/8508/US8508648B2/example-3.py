"""US8508648B2/example-3: miniature camera lens, 4 elements, 3.521 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.521 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.12, 0.675, (1.5311, 56)),
    (14.085, 0.16, None),
    (4.355, 0.3358, (1.585, 30)),
    (2.679, 0.448, None),  # 5
    (-1.763, 0.64, (1.5311, 56)),
    (-1.212, 0.1047, None),
    (1.3, 0.622, (1.5311, 56)),
    (0.936, 0.5, None),
    (INF, 0.3, (1.51633, 64.1)),  # 10
    (INF, 0.996, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2011926, 4.474444e-03, -8.050007e-02, 1.105939e-01, -1.175094e-01, 0.0, 0.0, 0.0),
    3: (0.0, -1.532164e-01, -1.331893e-01, 1.589361e-01, -9.474531e-02, 0.0, 0.0, 0.0),
    4: (0.0, -1.874644e-01, -3.946004e-01, 3.959899e-01, -3.055247e-02, -3.860543e-02, -2.224384e-03, 0.0),
    5: (1.544106, 2.066459e-03, -2.627288e-01, 2.779627e-01, -9.01083e-02, -2.16289e-02, 1.531997e-02, 0.0),
    6: (-16.19538, -9.809241e-03, 1.411887e-01, -1.075657e-01, 2.99848e-02, 2.706104e-03, -3.165825e-03, 0.0),
    7: (-1.037851, -1.282144e-02, 4.784513e-02, 1.469272e-02, -4.113369e-03, 9.159603e-04, -6.784094e-04, 0.0),
    8: (-8.105715, -1.396818e-01, 7.24201e-02, -3.573891e-02, 1.453834e-02, -4.055814e-03, 4.552089e-04, 9.047104e-06),
    9: (-4.97416, -9.060108e-02, 2.414853e-02, -2.729651e-03, -1.069978e-03, 3.58169e-04, -3.23077e-05, -6.723086e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8508648B2/example-3")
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
