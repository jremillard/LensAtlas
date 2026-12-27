"""US12078781B2/example-6: camera lens, 10 elements, 31.22 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 31.22 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-64.5719, 1.92, (1.88202, 37.22)),  # 1
    (15.0, 3.29, None),
    (17.1827, 2.89, (1.85451, 25.15)),
    (-68.0034, 3.36, None),
    (INF, 4.2, None),  # 5: stop
    (-13.4675, 1.44, (1.9515, 29.83)),
    (-16.2635, 1.34, None),
    (-35.6978, 1.0, (1.92286, 20.88)),
    (23.8289, 5.51, (1.497, 81.54)),
    (-12.0465, 0.1, None),  # 10
    (273.9307, 4.69, (1.788, 47.37)),
    (-15.0001, 1.5, None),
    (74.3499, 3.04, (2.1042, 17.02)),
    (-42.6291, 0.71, (1.95375, 32.32)),
    (15.0, 13.0, None),  # 15
    (258.8635, 4.69, (1.48749, 70.24)),
    (-18.1519, 1.1, (1.816, 46.62)),
    (-62.7756, 18.39, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.01269, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.6653916e-04, -1.2304628e-05, 2.2964645e-07, -2.2792735e-09, -8.8886102e-12, 4.0832323e-13, -2.2479098e-15),
    2: (0.0, 4.7809649e-04, -1.1383025e-05, 1.0984164e-07, 1.591598e-09, -3.6617423e-11, -1.0568088e-12, 2.413677e-14),
    6: (0.0, 2.7668107e-04, -3.152645e-07, -2.3411177e-08, -2.9892902e-09, 3.7842314e-11, 1.8954014e-13, -1.1887109e-15),
    7: (0.0, 4.4873551e-04, 1.5184738e-06, -2.5516607e-08, -1.6845313e-09, 1.3725476e-11, 2.8227264e-13, -1.1082004e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-6")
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
