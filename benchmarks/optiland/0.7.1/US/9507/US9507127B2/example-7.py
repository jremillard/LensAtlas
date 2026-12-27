"""US9507127B2/example-7: camera lens, 7 elements, 4.85 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.2002, 0.8, (1.755, 52.3)),  # 1
    (3.6961, 1.9, None),
    (55.0693, 2.2229, (1.6889, 31.1)),
    (-12.7671, 0.3, None),
    (29.9751, 3.8589, (1.618, 63.3)),  # 5
    (-6.0355, 0.2, None),
    (INF, 0.7499, None),  # 7: stop
    (-6.4492, 1.0, (1.7847, 26.3)),
    (15.1017, 0.6, None),
    (200.2246, 2.6815, (1.6935, 53.2)),  # 10
    (-6.0645, 0.1072, None),
    (6.6032, 3.4, (1.618, 63.3)),
    (-7.3535, 1.0969, None),
    (-4.9733, 0.8502, (1.7847, 26.3)),
    (INF, 0.7, None),  # 15
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 2.24085, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (0.0, 9.8386231e-03, -1.8422509e-02, 1.7331268e-02, -8.4402051e-03, 1.4935082e-03, 3.3546519e-04, -1.7887601e-04, 2.074478e-05, 0.0),
    10: (0.0, -1.9755946e-03, 2.4058701e-03, -2.7371272e-03, 1.1100397e-03, -2.1077791e-04, -3.589396e-05, 3.2091205e-05, -1.4897266e-05, 2.8050963e-06),
    11: (0.0, 5.4668551e-03, -8.6913399e-03, 6.2846647e-03, -1.9831987e-03, -5.4269565e-05, 1.4801958e-04, 6.527676e-06, -1.7042864e-05, 2.7217627e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
