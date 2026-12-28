"""US11199686B2/embodiment-1: wide-angle lens, 7 elements, 1.429 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.429 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.467, 2.6, (1.945, 17.9)),  # 1
    (5.152, 4.378, None),
    (-19.238, 1.652, (1.743, 49.3)),
    (3.442, 1.66, None),
    (INF, 5.2, (1.945, 17.9)),  # 5
    (INF, 0.5, None),
    (10.419, 1.313, (1.922, 20.8)),
    (-16.341, 1.287, None),
    (INF, 0.0, None),  # 9: stop
    (5.65, 1.07, (1.833, 37.2)),  # 10
    (83.268, 1.057, None),
    (-14.545, 0.48, (1.945, 17.9)),
    (2.707, 1.555, (1.755, 52.3)),
    (-19.636, 0.84, None),
    (3.306, 2.015, (1.497, 81.5)),  # 15
    (-193.026, 0.776, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.377, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-9.87, 9.48e-04, -7.06e-05, 2.98e-06, -4.8e-08),
    4: (-2.71, 9.74e-03, -1.53e-04, -1.49e-05, 3.14e-06),
    15: (-0.942, -1.23e-03, 2.64e-04, -2.19e-05, 1.39e-06),
    16: (-58.8, -6.81e-06, 2.32e-04, -2.87e-05, 1.63e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11199686B2/embodiment-1")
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
