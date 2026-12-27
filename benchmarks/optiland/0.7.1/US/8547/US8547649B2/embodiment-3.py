"""US8547649B2/embodiment-3: miniature camera lens, 5 elements, 5.63 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.63 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.06, None),  # 1: stop
    (2.934507, 1.251576, (1.531, 56)),
    (-3.65097, 0.057732, None),
    (-43.3973, 0.387851, (1.607, 27)),
    (3.57248, 0.77182, None),  # 5
    (-2.35536, 0.73188, (1.514, 57)),
    (-1.63916, 0.06, None),
    (-13.3022, 0.563425, (1.607, 27)),
    (-48.8062, 0.518976, None),
    (2.022648, 0.602701, (1.531, 56)),  # 10
    (1.223396, 0.542734, None),
    (INF, 0.3, (1.5168, 64.167336)),
    (INF, 0.726281, None),
    (INF, 0.4, (1.5168, 64.167336)),
    (INF, 0.048205, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-2.79007, -3.2e-04, -6.93e-03, -8.09e-05),
    3: (0.014251, -1.208e-02, -5.79e-03, -2.2e-04),
    4: (-429.018, -1.579e-02, 4.587e-03, -9.8e-04),
    5: (-1.07654, -6.87e-03, 5.291e-03, 1.016e-03),
    6: (-2.02436, 3.291e-03, 4.976e-03, 2.467e-03),
    7: (-2.05811, 3.1569e-02, -2.48e-03, 8.12e-04),
    8: (-840.609, 6.125e-03, -5.24e-03, 1.87e-04),
    9: (403.1097, -3.2e-04, -2.58e-03, -4.13e-05),
    10: (-20.4234, -3.519e-02, 9.2e-04, 2.91e-04),
    11: (-7.13598, -2.203e-02, 1.276e-03, -3.48e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8547649B2/embodiment-3")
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
