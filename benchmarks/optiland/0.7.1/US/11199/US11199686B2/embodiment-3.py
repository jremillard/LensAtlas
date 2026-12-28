"""US11199686B2/embodiment-3: wide-angle lens, 7 elements, 1.344 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 1.344 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.246, 1.377, (1.755, 52.3)),  # 1
    (5.17, 3.484, None),
    (30.811, 0.517, (1.755, 52.3)),
    (3.27, 2.236, None),
    (INF, 6.457, (1.922, 20.8)),  # 5
    (INF, 0.833, None),
    (-8.807, 1.193, (1.697, 55.5)),
    (-4.975, 0.087, None),
    (4.408, 1.325, (1.743, 49.3)),
    (41.63, 0.398, None),  # 10
    (INF, 1.563, None),  # 11: stop
    (-6.997, 0.554, (1.805, 25.5)),
    (2.733, 1.923, (1.755, 52.3)),
    (-6.488, 0.096, None),
    (5.286, 1.388, (1.619, 63.9)),  # 15
    (-80.176, 0.775, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.525, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.728, 1.04e-03, 9.09e-06, 8.23e-06, 9.81e-07),
    10: (35.5, 9.4e-04, -1.54e-04, 5.54e-05, -3.67e-06),
    15: (0.0425, -3.12e-03, -2.29e-04, -4.81e-05, -3.43e-06),
    16: (13.2, -8.73e-04, -1.62e-04, -8.35e-05, 4.76e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11199686B2/embodiment-3")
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
