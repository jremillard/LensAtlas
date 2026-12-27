"""US7289275B2/example-10: camera lens, 7 elements, 4.69 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.69 / 2.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.388, 1.8, (1.882997, 40.8)),  # 1
    (5.087, 2.9, None),
    (9.529, 1.75, (1.92286, 18.9)),
    (16.168, 20.79, None),
    (INF, 0.1, None),  # 5: stop
    (13.199, 1.5, (1.693501, 53.2)),
    (554.461, 0.1, None),
    (6.184, 2.25, (1.696797, 55.5)),
    (-18.358, 1.6, (1.901355, 31.6)),
    (5.115, 0.81, None),  # 10
    (22.733, 1.3, (1.719995, 50.2)),
    (-16.955, 5.06, None),
    (16.884, 1.6, (1.48749, 70.2)),
    (-49.68, 3.58, None),
    (INF, 1.0, (1.51633, 64.1)),  # 15
    (INF, 0.500551, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.49618, 8.75196e-04, -3.59972e-07, 3.46972e-10),
    8: (-0.433552, 1.86343e-04, 5.39556e-06, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7289275B2/example-10")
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
