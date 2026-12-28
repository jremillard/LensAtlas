"""US7961408B2/table-1: wide-angle lens, 5 elements, 2.294 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.294 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.17, 0.7, (1.543, 55.5)),  # 1
    (1.686, 0.54, None),
    (3.733, 0.4, (1.585, 30)),
    (2.268, 0.15, None),
    (9.677, 1.69, (1.697, 55.4)),  # 5: stop
    (-1.9, 0.05, None),
    (4.518, 1.92, (1.697, 55.4)),
    (-2.0, 0.5, (1.847, 23.8)),
    (-27.377, 0.76, None),
    (INF, 0.3, (1.517, 64.2)),  # 10
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-411.03278, 1.05e-02, 0.0),
    2: (1.36376, -3.758e-02, 0.0),
    3: (-15.66895, -1.3456e-01, 8.5e-04),
    4: (3.66812, -1.6242e-01, -5.56e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7961408B2/table-1")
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
