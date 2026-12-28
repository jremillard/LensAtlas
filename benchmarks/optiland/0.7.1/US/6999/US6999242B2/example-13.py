"""US6999242B2/example-13: camera lens, 7 elements, 1 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.686, 0.21, (1.80238, 40.8)),  # 1
    (0.838, 0.31, None),
    (1.532, 0.29, (1.84666, 23.9)),
    (4.456, 2.6, None),
    (INF, 0.11, None),  # 5: stop
    (0.884, 0.44, (1.7433, 49.3)),
    (-3.817, 0.1, (1.60342, 38)),
    (0.715, 0.09, None),
    (2.243, 0.09, (1.698947, 30.1)),
    (0.828, 0.31, (1.603112, 60.6)),  # 10
    (-3.729, 0.77, None),
    (2.648, 0.21, (1.603112, 60.6)),
    (44.247, 0.43, None),
    (INF, 0.44, (1.51633, 64.1)),
    (INF, 0.339516, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.3, 1.1888e-01, 8.30828e-02, -2.46182e-01, 3.32011e-01, -1.68932e-01),
    6: (-0.0946702, -7.14402e-02, -3.93806e-02, -9.10926e-02, -4.05399e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US6999242B2/example-13")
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
