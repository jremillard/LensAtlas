"""US10241307B2/example-4: telephoto lens, 19 elements, 392.31 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 392.31 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (139.744, 13.0, (1.48749, 70.23)),  # 1
    (3047.125, 1.0, None),
    (70.767, 18.0, (1.43875, 94.66)),
    (294.082, 22.5, None),
    (212.575, 3.4, (1.7725, 49.6)),  # 5
    (44.874, 14.8, (1.43875, 94.66)),
    (488.117, 0.93, None),
    (79.987, 11.5, (1.43875, 94.66)),
    (-105.507, 2.8, (1.6968, 55.53)),
    (230.159, 27.32, None),  # 10
    (-600.276, 6.0, (1.68893, 31.07)),
    (-42.148, 1.7, (1.91082, 35.25)),
    (-119.862, 3.0, None),
    (INF, 17.0, None),  # 14: stop
    (208.62, 2.1, (1.8081, 22.76)),  # 15
    (-130.039, 0.85, (1.83481, 42.73)),
    (37.158, 29.11, None),
    (33.257, 1.0, (1.92286, 20.88)),
    (26.59, 5.0, (1.48749, 70.23)),
    (-125.168, 3.6, None),  # 20
    (110.766, 3.0, (1.8081, 22.76)),
    (-45.578, 0.9, (1.734, 51.47)),
    (22.744, 3.78, None),
    (-42.343, 0.9, (1.755, 52.32)),
    (57.537, 3.3, None),  # 25
    (65.519, 6.7, (1.72825, 28.46)),
    (-29.177, 2.2, (1.92286, 20.88)),
    (-84.818, 0.2, None),
    (52.681, 7.5, (1.738, 32.26)),
    (-29.458, 2.3, (1.94595, 17.98)),  # 30
    (-65.933, 34.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.8701e-07, -9.22454e-11, -2.58615e-14, -1.88249e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241307B2/example-4")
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
