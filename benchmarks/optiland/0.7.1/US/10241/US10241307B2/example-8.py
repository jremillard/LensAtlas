"""US10241307B2/example-8: telephoto lens, 19 elements, 391.98 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 391.98 / 4.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (258.546, 10.0, (1.48749, 70.23)),  # 1
    (-1406.852, 2.0, None),
    (80.992, 17.0, (1.497, 81.54)),
    (837.994, 0.7, (1.6, 41)),
    (225.921, 53.21, None),  # 5
    (124.468, 3.2, (1.83481, 42.73)),
    (44.039, 11.0, (1.43875, 94.66)),
    (147.154, 0.4, None),
    (53.474, 9.8, (1.43875, 94.66)),
    (-114.559, 2.9, (1.7725, 49.6)),  # 10
    (115.702, 25.05, None),
    (107.147, 7.8, (1.71736, 29.52)),
    (-77.114, 2.0, (1.91082, 35.25)),
    (-665.155, 3.33, None),
    (INF, 21.25, None),  # 15: stop
    (278.186, 2.1, (1.8081, 22.76)),
    (-100.028, 0.8, (1.713, 53.87)),
    (32.155, 23.21, None),
    (39.029, 5.4, (1.43875, 94.66)),
    (-97.053, 3.91, None),  # 20
    (43.671, 2.45, (1.92286, 20.88)),
    (158.301, 0.9, (1.618, 63.4)),
    (17.805, 3.92, None),
    (-43.778, 0.9, (1.6968, 55.53)),
    (84.322, 3.31, None),  # 25
    (37.705, 8.04, (1.74951, 35.33)),
    (-35.693, 1.8, (1.92286, 20.88)),
    (63.424, 0.3, None),
    (41.873, 8.63, (1.74077, 27.79)),
    (-23.209, 2.3, (1.92286, 20.88)),  # 30
    (-60.07, 32.98, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -7.35194e-09, -6.5969e-13, -2.29181e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241307B2/example-8")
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
