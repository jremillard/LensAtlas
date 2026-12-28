"""US8547649B2/embodiment-4: miniature camera lens, 5 elements, 5.06 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.06 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.83374, 0.516371, (1.535, 56)),
    (-33.5741, 0.390597, None),
    (191.8077, 0.334781, (1.607, 27)),
    (3.482144, 0.11527, None),  # 5
    (5.366991, 0.742505, (1.535, 57)),
    (-12.1643, 0.66271, None),
    (-1.90714, 0.656841, (1.531, 56)),
    (-1.40164, 0.315902, None),
    (4.063234, 1.041432, (1.531, 56)),  # 10
    (1.563888, 0.645652, None),
    (INF, 0.3, (1.5168, 64.167336)),
    (INF, 0.566297, None),
    (INF, 0.318664, (1.5168, 64.167336)),
    (INF, 0.041506, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.21071, -8.5e-04, -3.68e-03, -6.7e-04, -2.38e-03),
    3: (753.2901, -6.58e-03, -4.1e-04, -2.85e-03, -1.1e-03),
    4: (-1037.23, -1.001e-02, 1.48e-04, 1.259e-03, -3.56e-05),
    5: (-0.15723, -1.2e-04, -4.5e-04, 2.14e-04, 1.6e-04),
    6: (6.331358, 3.7e-07, -4.52e-08, 5.77e-07, 5.18e-07),
    7: (37.21635, -3.22e-09, 3.33e-06, 7.27e-07, 3.23e-08),
    8: (-0.63993, 1.2823e-02, 1.158e-03, 5.54e-04, -2e-04),
    9: (-0.87743, 1.8622e-02, 4.339e-03, 2.01e-04, 1.13e-04),
    10: (-33.4635, -2.305e-02, 9.74e-04, 2.94e-04, -8.2e-05),
    11: (-5.51178, -1.904e-02, 2.127e-03, -2e-04, 4e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8547649B2/embodiment-4")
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
