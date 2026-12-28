"""US11415775B2/embodiment-1: wide-angle lens, 7 elements, 1.62 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1.62 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (16.476266, 1.004595, (1.804, 46.59)),  # 1
    (4.376092, 2.790159, None),
    (29.146981, 0.543682, (1.589, 61.25)),
    (4.183646, 1.567953, None),
    (26.082369, 0.500312, (1.755, 52.34)),  # 5
    (4.198447, 0.68403, None),
    (8.2129, 2.129112, (1.923, 20.88)),
    (-8.2129, 0.633344, None),
    (INF, 1.535645, None),  # 9: stop
    (-28.458624, 0.502904, (1.946, 17.98)),  # 10
    (4.955436, 3.082691, (1.691, 54.86)),
    (-4.955436, 0.095714, None),
    (5.596978, 3.098848, (1.554, 71.72)),
    (-11.364539, 2.3, None),
    (INF, 0.8, (1.517, 64.21)),  # 15
    (INF, 0.731935, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (30.484932, 6.27481e-03, -4.257815e-04, 5.344742e-06, 5.59371e-08),
    4: (0.798868, 7.274487e-03, -9.849226e-05, -3.069595e-05, -7.350995e-06),
    13: (-1.134628, -9.152092e-04, 1.137297e-04, -1.069101e-05, 3.329655e-07),
    14: (-4.818635, -9.868806e-04, 1.428615e-04, -1.390002e-05, 4.432497e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11415775B2/embodiment-1")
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
