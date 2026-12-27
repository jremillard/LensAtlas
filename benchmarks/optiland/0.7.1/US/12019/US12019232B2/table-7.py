"""US12019232B2/table-7: miniature camera lens, 2 elements, 0.431 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 10.0
STOP = 1
EPD = 0.431 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.036238, None),  # 1: stop
    (-1.390305, 0.299434, (1.851, 40.1)),
    (-0.337879, 0.014941, None),
    (3.69432, 0.287934, (1.693, 53.2)),
    (10.089118, 0.0414, None),  # 5
    (INF, 0.21, (1.517, 64.21)),
    (INF, 0.116526, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-31.502214, -7.947864e+00, -6.07916e+02, 2.362574e+04, 2.007734e+06, -3.456522e+07),
    3: (-6.238409, -1.488791e+01, 5.136952e+01, 2.634288e+03, -8.192043e+04, 7.104203e+05),
    4: (48.997994, 1.455697e+00, -4.348394e+00, -4.864979e+01, 9.608992e+01, 4.749488e+03),
    5: (-41.511618, 4.789144e+00, -2.593538e+01, -2.827323e+01, 2.818327e+02, 1.520219e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12019232B2/table-7")
lens.surfaces.add(index=0, thickness=OBJECT_DISTANCE)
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
