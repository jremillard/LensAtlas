"""US9063320B2/embodiment-5: miniature camera lens, 6 elements, 7.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 7.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.346, 1.396, (1.544, 56.11)),  # 1
    (-181.735, 0.161, None),  # 2: stop
    (7.383, 0.58, (1.651, 21.54)),
    (3.267, 0.793, None),
    (131.746, 0.568, (1.544, 56.11)),  # 5
    (-20.926, 0.04, None),
    (9.63, 0.548, (1.544, 56.11)),
    (8.955, 0.624, None),
    (-13.88, 1.587, (1.531, 55.75)),
    (-1.715, 0.232, None),  # 10
    (-9.603, 0.9, (1.544, 56.11)),
    (2.076, 0.538, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),  # 15
    (INF, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.9045e-04, 9.0958e-05, 3.5561e-05, 2.8531e-06, 0.0, 0.0),
    2: (0.0, -4.0164e-03, 4.3586e-03, -1.043e-03, 7.9637e-05, 0.0, 0.0),
    3: (0.0, -2.331e-02, 9.3867e-03, -2.2916e-03, 1.9297e-04, 0.0, 0.0),
    4: (0.0, -2.3099e-02, 7.2908e-03, -1.7619e-03, 1.7731e-04, 0.0, 0.0),
    5: (0.0, -3.9754e-03, -1.0856e-03, 1.2058e-04, -1.1398e-04, 0.0, 0.0),
    6: (0.0, -1.8281e-03, -4.3708e-04, -4.0507e-05, -6.6603e-05, 0.0, 0.0),
    7: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    8: (0.0, -1.3016e-02, -4.0466e-04, -1.0013e-05, -8.3743e-07, 0.0, 0.0),
    9: (0.0, -2.4335e-03, 7.575e-05, -6.4068e-04, 1.0844e-04, -1.2481e-05, 0.0),
    10: (-4.5244, -1.269e-02, 2.3371e-03, -3.8086e-04, 3.2152e-05, -6.7759e-07, 0.0),
    11: (-156.57, -1.5362e-02, 9.3412e-04, 3.4638e-05, -3.3661e-06, 5.7801e-08, 0.0),
    12: (-7.8307, -1.0542e-02, 1.1403e-03, -1.0904e-04, 6.2237e-06, -2.0649e-07, 3.3869e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9063320B2/embodiment-5")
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
