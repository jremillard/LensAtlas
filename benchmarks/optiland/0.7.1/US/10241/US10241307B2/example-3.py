"""US10241307B2/example-3: telephoto lens, 19 elements, 391.51 mm, f/4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 391.51 / 4.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (157.829, 12.0, (1.48749, 70.23)),  # 1
    (1556.845, 13.0, None),
    (78.913, 15.0, (1.43875, 94.66)),
    (271.394, 29.5, None),
    (168.782, 3.4, (1.804, 46.58)),  # 5
    (49.568, 12.1, (1.43875, 94.66)),
    (291.118, 1.55, None),
    (83.191, 12.2, (1.43875, 94.66)),
    (-102.344, 3.0, (1.6968, 55.53)),
    (419.681, 25.05, None),  # 10
    (497.116, 8.0, (1.72151, 29.23)),
    (-47.058, 2.7, (1.90366, 31.32)),
    (-196.236, 7.0, None),
    (INF, 19.0, None),  # 14: stop
    (245.299, 2.1, (1.8081, 22.76)),  # 15
    (-128.004, 0.85, (1.804, 46.58)),
    (35.052, 28.41, None),
    (31.126, 1.0, (1.92286, 20.88)),
    (24.901, 5.0, (1.48749, 70.23)),
    (-128.917, 3.6, None),  # 20
    (112.269, 3.0, (1.8081, 22.76)),
    (-46.676, 0.9, (1.734, 51.47)),
    (22.422, 3.85, None),
    (-41.208, 0.9, (1.755, 52.32)),
    (72.18, 3.44, None),  # 25
    (50.663, 6.77, (1.738, 32.26)),
    (-32.312, 2.5, (1.92286, 20.88)),
    (-78.822, 0.2, None),
    (75.046, 7.5, (1.738, 32.26)),
    (-27.201, 2.3, (1.92286, 20.88)),  # 30
    (-75.38, 31.21, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.15e-07, -7.35663e-11, -1.26184e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10241307B2/example-3")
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
