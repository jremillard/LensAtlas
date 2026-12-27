"""US8982482B2/example-1: camera lens, 6 elements, 17.23 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 17.23 / 2.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (57.756, 1.35, (1.48749, 70.23)),  # 1
    (8.748, 2.61, None),
    (18.405, 2.28, (1.834, 37.16)),
    (-18.683, 0.69, (1.56732, 42.82)),
    (47.929, 1.84, None),  # 5
    (INF, 4.17, None),  # 6: stop
    (-9.799, 0.8, (1.75211, 25.05)),
    (91.681, 5.01, (1.72916, 54.68)),
    (-10.316, 0.13, None),
    (22.803, 3.8, (1.53071, 55.67)),  # 10
    (-63.928, 17.15, None),
    (INF, 4.05, (1.51633, 64.14)),
    (INF, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-0.016, -4.37943e-08, 3.51554e-08, 2.38957e-09),
    11: (-27.269, 4.45183e-05, -2.16109e-08, 3.47481e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982482B2/example-1")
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
