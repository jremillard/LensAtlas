"""US7390098B2/table-13: camera lens, 11 elements, 7.104 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.104 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.588, 3.5, (1.49015, 57.2)),  # 1: stop
    (26.848, 17.3, None),
    (-551.85, 2.0, (1.713, 53.9)),
    (19.76, 38.0, None),
    (INF, 20.0, None),  # 5
    (42.88, 3.2, (1.80517, 25.5)),
    (-5270.0, 0.3, None),
    (31.933, 1.5, (1.713, 53.9)),
    (18.141, 10.1, None),
    (21.577, 3.0, (1.64769, 33.8)),  # 10
    (36.52, 5.5, None),
    (INF, 8.6, None),
    (-91.5, 1.5, (1.834, 33.3)),
    (26.351, 5.5, (1.48749, 70.4)),
    (-44.091, 0.3, None),  # 15
    (112.115, 1.5, (1.80517, 25.5)),
    (24.69, 6.5, (1.5168, 64.2)),
    (-56.75, 0.3, None),
    (34.91, 6.5, (1.497, 81.6)),
    (-46.965, 22.0, None),  # 20
    (65.0, 3.8, (1.834, 33.3)),
    (INF, 12.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.44121, 8.58356e-06, -6.56373e-10, -2.58456e-12, 3.17977e-15),
    2: (-3.8704, 2.22619e-05, -1.56617e-08, 9.58095e-12, -1.54987e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7390098B2/table-13")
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
