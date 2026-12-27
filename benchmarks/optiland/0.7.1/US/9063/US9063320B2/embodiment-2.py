"""US9063320B2/embodiment-2: miniature camera lens, 6 elements, 7.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 7.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.25, 1.472, (1.544, 56.11)),  # 1
    (1571.375, 0.173, None),  # 2: stop
    (7.284, 0.58, (1.651, 21.54)),
    (3.311, 0.543, None),
    (-26.067, 0.55, (1.531, 55.75)),  # 5
    (-17.286, 0.04, None),
    (10.276, 0.657, (1.531, 55.75)),
    (17.456, 0.727, None),
    (-8.081, 1.6, (1.531, 55.75)),
    (-1.442, 0.077, None),  # 10
    (-8.204, 0.949, (1.531, 55.75)),
    (1.757, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),  # 15
    (INF, 0.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.8742e-04, 1.8688e-04, 4.2207e-06, 6.7137e-06, 0.0, 0.0),
    2: (0.0, -7.6978e-03, 6.0522e-03, -1.4329e-03, 1.1431e-04, 0.0, 0.0),
    3: (0.0, -2.9707e-02, 1.2506e-02, -3.0447e-03, 2.5684e-04, 0.0, 0.0),
    4: (0.0, -2.6824e-02, 9.2188e-03, -2.0903e-03, 2.0186e-04, 0.0, 0.0),
    7: (0.0, -1.2424e-02, 6.932e-05, 1.6027e-04, -2.6072e-05, 0.0, 0.0),
    8: (0.0, -9.165e-03, -3.1691e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.0947e-03, 4.3039e-04, -6.445e-04, 1.1453e-04, -9.7778e-06, 0.0),
    10: (-4.578, -1.828e-02, 3.0519e-03, -5.1179e-04, 3.5815e-05, 2.0824e-07, 0.0),
    11: (-205.69, -1.3414e-02, 7.5877e-04, 2.3031e-05, -1.6249e-06, 6.4337e-09, 0.0),
    12: (-7.9521, -9.7786e-03, 1.0701e-03, -1.0836e-04, 6.4484e-06, -2.2542e-07, 3.7468e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9063320B2/embodiment-2")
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
