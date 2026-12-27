"""US10663705B2/example-14: camera lens, 14 elements, 14.43 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 14.43 / 1.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.0, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (25.869, 1.5, (1.497, 81.61)),
    (14.487, 7.83, None),
    (37.032, 3.88, (2.001, 29.14)),  # 5
    (-88.764, 1.0, (1.72916, 54.68)),
    (23.657, 5.07, None),
    (-14.752, 1.2, (1.85478, 24.8)),
    (-1625.256, 4.56, (1.72916, 54.68)),
    (-21.24, 0.4, None),  # 10
    (267.339, 4.29, (2.001, 29.14)),
    (-30.803, 0.4, None),
    (32.576, 5.66, (1.72916, 54.68)),
    (-29.862, 1.2, (2.001, 29.14)),
    (-149.921, 1.0, None),  # 15
    (INF, 4.1, None),  # 16: stop
    (75.163, 1.2, (1.88202, 37.22)),
    (17.953, 8.46, None),
    (290.903, 5.96, (1.72916, 54.68)),
    (-17.556, 1.0, None),  # 20
    (-17.137, 1.0, (1.84666, 23.78)),
    (-25.469, 2.1, None),
    (39.348, 4.83, (1.72916, 54.68)),
    (-40.934, 1.0, (1.84666, 23.78)),
    (-132.577, 11.0, None),  # 25
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.16977e-05, 4.90705e-08, 8.33904e-11),
    4: (0.0, -3.93825e-05, 1.9426e-08, -2.98886e-10),
    17: (0.0, -1.27936e-04, 1.06204e-06, -4.99338e-09),
    18: (0.906, -1.47742e-04, 9.31301e-07, -5.48604e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-14")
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
