"""US9661199B2/table-15: camera lens, 4 elements, 36.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 36.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.72, 3.939, (1.8, 45.5)),  # 1
    (58.37, 0.05, None),
    (19.71, 1.7, (1.63, 23)),
    (13.23, 4.138, None),
    (INF, 3.529, None),  # 5: stop
    (-72.43, 3.189, (1.63, 23)),
    (41.38, 1.321, None),
    (173.3, 5.133, (1.8, 45.5)),
    (-21.66, 23.06, None),
    (INF, 0.7, (1.52, 64.2)),  # 10
    (INF, 3.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0593, 8.62e-06, -1.8e-08, 4.38e-10, -1.46e-13),
    2: (1.0, 1.54e-05, 2.02e-08, -4.98e-10, 1.28e-12),
    3: (-1.0, -8.24e-05, 1.08e-06, -8.4e-09, 2.4e-11),
    4: (-0.435, -1.12e-04, 1.25e-06, -9.03e-09, 2.96e-11),
    6: (1.0, -1.85e-04, 6.47e-07, -2.38e-09, -6.57e-12),
    7: (-1.0, -1.41e-04, 7.37e-07, -2.21e-09, 2.35e-12),
    8: (1.0, -6.67e-06, -1.01e-07, 9.52e-10, -2.29e-12),
    9: (0.8, 7.72e-06, 6.27e-08, -3.29e-10, 2.55e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9661199B2/table-15")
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
