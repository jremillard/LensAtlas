"""US9323027B2/embodiment-3: miniature camera lens, 5 elements, 1.553 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.553 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.9285, 0.6, (1.713, 53.94)),  # 1
    (2.5774, 2.3248, None),
    (-4.6463, 2.0612, (1.636, 23.89)),
    (-2.9341, 0.414, None),
    (INF, 0.2553, None),  # 5: stop
    (-3.0128, 1.8973, (1.532, 55.86)),
    (-2.6153, 0.1, None),
    (2.612, 1.8884, (1.532, 55.86)),
    (-1.7033, 0.0977, None),
    (-1.5162, 0.3735, (1.636, 23.89)),  # 10
    (-6.2664, 1.0, None),
    (INF, 0.7, (1.517, 64.2)),
    (INF, 0.6058, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.6e-03, 2e-04, -1e-04, 0.0),
    4: (0.0, 2.43e-02, -4e-03, 7e-04, 0.0),
    6: (9.9406, 4.74e-02, 9.51e-02, -2.324e-01, 2.69e-01),
    7: (0.5068, -5.3e-03, -8.2e-03, 2.1e-03, -7e-04),
    8: (-1.3891, -1.7e-03, 3e-04, -8e-04, -6e-04),
    9: (-0.1709, 1.24e-02, 2.5e-03, 1.2e-03, 3e-04),
    10: (-0.3153, 1.16e-02, 9.6e-03, 2.1e-03, 6e-04),
    11: (0.0, 1.86e-02, 2.5e-03, 1.1e-03, -2e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9323027B2/embodiment-3")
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
