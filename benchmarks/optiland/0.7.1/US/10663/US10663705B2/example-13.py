"""US10663705B2/example-13: camera lens, 13 elements, 14.43 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 14.43 / 1.42

ROWS = [  # radius, thickness, (index, Abbe number)
    (65.393, 1.5, (1.48749, 70.23)),  # 1
    (17.0, 4.0, None),
    (29.854, 1.5, (1.497, 81.61)),
    (15.05, 5.3, None),
    (26.142, 5.48, (2.001, 29.14)),  # 5
    (-57.508, 1.0, (1.72916, 54.68)),
    (18.187, 8.78, None),
    (-17.166, 1.2, (1.85478, 24.8)),
    (40.532, 5.69, (1.72916, 54.68)),
    (-24.507, 0.4, None),  # 10
    (87.779, 4.9, (2.001, 29.14)),
    (-32.145, 0.4, None),
    (37.708, 5.99, (1.72916, 54.68)),
    (-23.914, 1.2, (2.001, 29.14)),
    (-337.234, 1.0, None),  # 15
    (INF, 4.1, None),  # 16: stop
    (57.399, 1.2, (1.9027, 31)),
    (19.133, 8.39, None),
    (244.887, 3.72, (1.603, 65.44)),
    (-33.663, 0.2, None),  # 20
    (72.29, 3.02, (1.497, 81.61)),
    (-49.74, 2.1, None),
    (55.596, 2.09, (1.618, 63.4)),
    (202.632, 11.0, None),
    (INF, 4.0, (1.51633, 64.14)),  # 25
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.54005e-05, -1.04347e-07, 1.95885e-10),
    4: (0.0, 6.23139e-06, -7.93262e-08, -4.84356e-10),
    17: (0.0, -6.71946e-05, 4.85285e-07, -1.88865e-09),
    18: (0.0, -6.450306e-05, 4.03838e-07, -1.69636e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10663705B2/example-13")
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
