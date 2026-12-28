"""US7961408B2/table-5: wide-angle lens, 5 elements, 1.933 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.933 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.72, 0.5, (1.485, 70.1)),  # 1
    (1.472, 1.25, None),
    (2.243, 0.67, (1.8, 40.8)),
    (1.615, 0.41, None),
    (11.394, 1.93, (1.697, 55.4)),  # 5: stop
    (-1.95, 0.16, None),
    (4.549, 1.78, (1.697, 55.4)),
    (-2.0, 0.5, (1.847, 23.8)),
    (-30.882, 0.8, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 0.9, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-93.51297, 1.29e-03, 4e-05),
    2: (-0.84112, 3.64e-03, 3.12e-03),
    3: (-0.94697, -1.272e-02, -2.689e-02),
    4: (0.86575, -2.96e-02, -4.753e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7961408B2/table-5")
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
