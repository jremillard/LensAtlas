"""US8654450B2/table-19: camera lens, 9 elements, 3.8 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 3.8 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.9203, 0.65, (1.8467, 23.7848)),  # 1
    (9.166, 2.8267, None),
    (INF, 5.5, (1.9229, 20.8804)),
    (INF, 0.0, None),
    (INF, 5.5, (1.9229, 20.8804)),  # 5
    (INF, 0.1, None),
    (19.9057, 2.6445, (1.6226, 58.164)),
    (-15.8959, 0.65, None),
    (-19.5232, 0.65, (1.883, 40.8054)),
    (11.0072, 0.8189, None),  # 10
    (-101.3319, 0.65, (1.618, 63.3959)),
    (6.8637, 1.5465, (1.9229, 20.8804)),
    (18.8729, 12.9284, None),
    (INF, 0.35, None),  # 14: stop
    (8.7188, 2.662, (1.6584, 50.8546)),  # 15
    (-8.2818, 0.8, (1.9108, 35.25)),
    (-5629.9446, 5.0638, None),
    (4.2746, 3.0969, (1.6063, 63.711)),
    (-49.8266, 0.796, None),
    (-12.1926, 0.8627, (1.817, 24.2)),  # 20
    (13.4082, 3.1464, None),
    (INF, 2.12, (1.5168, 64.1983)),
    (INF, 1.6372, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.229, -1.8796e-05, -1.7095e-07, 1.6655e-09, -1.448e-12),
    21: (10.0, 4.2222e-03, 3.1092e-04, -1.9492e-05, 9.8502e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654450B2/table-19")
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
