"""US9726867B2/example-3: wide-angle lens, 10 elements, 4.15 mm, f/1.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 4.15 / 1.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.6109, 1.1, (1.58313, 59.38)),  # 1
    (13.8811, 5.1479, None),
    (54.522, 1.1, (1.62041, 60.29)),
    (10.2456, 9.3591, None),
    (-25.6499, 4.6054, (1.59522, 67.74)),  # 5
    (17.1941, 4.0501, (1.738, 32.26)),
    (-257.1314, 15.1567, None),
    (INF, 7.9636, None),  # 8: stop
    (12.9349, 3.1313, (1.497, 81.61)),
    (-311.8984, 0.6768, None),  # 10
    (45.6652, 0.7624, (1.48749, 70.23)),
    (9.9025, 4.9423, (1.497, 81.54)),
    (-15.4488, 0.2585, None),
    (39.0656, 2.2483, (1.801, 34.97)),
    (7.4553, 3.6807, (1.497, 81.54)),  # 15
    (-30.2999, 0.7395, None),
    (134.5225, 3.5815, (1.48749, 70.23)),
    (40.2076, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 2.9667, None),  # 20
]

ASPHERES = {  # surface: K, A4, A5, ... A10
    9: (-0.42182936, -4.3996971e-05, 3.7835462e-06, 3.8817849e-06, -1.8838967e-06, 2.6303017e-07, -8.1721041e-09, -1.2541756e-09),
    10: (-47.443129, 1.858564e-04, -2.3767054e-05, 9.438347e-06, -1.3218988e-06, -5.5573829e-08, 2.7717808e-08, -2.4435784e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9726867B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
