"""US7961408B2/table-9: wide-angle lens, 5 elements, 2.462 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.462 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (31.5368, 0.58, (1.543, 55.5)),  # 1
    (1.9734, 0.86, None),
    (7.7013, 2.03, (1.607, 27)),
    (3.1242, 0.37, None),
    (6.3582, 2.15, (1.744, 44.9)),  # 5: stop
    (-2.8769, 0.98, None),
    (4.7313, 1.59, (1.696, 55.4)),
    (-2.5846, 0.81, (1.846, 23.8)),
    (186.0, 0.98, None),
    (INF, 0.3, (1.517, 64.1)),  # 10
    (INF, 1.34, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (114.90755, 5.0821e-03, 6e-05),
    2: (0.55265, -5.8137e-03, 0.0),
    3: (-66.76446, -2.2212e-03, -3.77e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7961408B2/table-9")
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
