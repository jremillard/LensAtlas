"""US8665533B2/embodiment-2: camera lens, 5 elements, 6.49 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.49 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (116.257, 0.5, (1.517, 52.1)),  # 1
    (4.892, 1.144, None),
    (5.798, 1.411, (1.821, 24.1)),
    (7.251, 10.433, None),
    (INF, 0.0, None),  # 5: stop
    (3.904, 1.373, (1.768, 49.2)),
    (-18.243, 0.2, None),
    (8.345, 0.654, (1.821, 24.1)),
    (2.807, 4.671, None),
    (300.0, 1.407, (1.883, 40.8)),  # 10
    (-14.64, 2.99, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),
    (INF, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.724137, -5.379161e-05, -3.00235e-07, -1.78174e-06, 9.753703e-08),
    4: (-8.779591, 2.015009e-03, -1.757522e-04, 6.151275e-06, -6.577599e-08),
    6: (-1.106201, 7.13652e-04, -2.239024e-05, -1.864413e-05, 0.0),
    8: (1.118837, -4.127844e-03, 6.558722e-04, 0.0, 0.0),
    9: (-1.0, 1.414752e-03, 1.215779e-03, -1.505824e-05, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8665533B2/embodiment-2")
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
