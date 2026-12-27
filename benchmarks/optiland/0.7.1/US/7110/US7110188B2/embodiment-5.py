"""US7110188B2/embodiment-5: camera lens, 5 elements, 6.3 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.3 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (-2.589, 1.0, (1.525, 56)),  # 1
    (-3.717, 0.2, None),
    (INF, 0.3, None),  # 3: stop
    (3.807, 2.82, (1.7725, 49.6)),
    (-3.247, 0.5, (1.80518, 25.4)),  # 5
    (-108.582, 1.78, None),
    (-1.383, 0.8, (1.525, 56)),
    (-1.527, 0.28, None),
    (-17.905, 1.14, (1.525, 56)),
    (-191.94, 0.5, None),  # 10
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 0.2, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.535706, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.78123, 1.53449e-03, 1.02054e-04, -1.22333e-06, 0.0, 0.0),
    2: (0.015488, 8.41192e-03, -5.80279e-05, 2.79449e-05, 0.0, 0.0),
    7: (-1.44086, -5.28384e-02, 9.44615e-03, 1.93019e-03, -4.16332e-04, 0.0),
    8: (-0.916098, -9.38012e-04, 2.19031e-03, 1.06223e-03, -8.94564e-05, 0.0),
    9: (0.381666, -3.43659e-03, -6.72019e-05, -5.99934e-05, -7.68731e-06, 2.1546e-06),
    10: (0.01, -1.24178e-02, 7.5502e-04, -8.1415e-05, 1.8005e-06, 8.6085e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7110188B2/embodiment-5")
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
