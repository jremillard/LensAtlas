"""US8842378B2/example-6: miniature camera lens, 4 elements, 4.787 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.787 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.717, 0.5855, (1.5247, 56.2)),
    (-7.143, 0.05, None),
    (101.561, 0.28, (1.585, 29)),
    (2.965, 1.1446, None),  # 5
    (-1.358, 0.5804, (1.585, 29)),
    (-1.606, 0.05, None),
    (1.721, 0.6703, (1.5247, 56.2)),
    (1.452, 0.7, None),
    (INF, 0.3, (1.51633, 64.12)),  # 10
    (INF, 0.977, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.2845553, -4.949311e-03, -8.999397e-02, 1.403312e-01, -1.330315e-01, 0.0, 0.0, 0.0),
    3: (-102.4526, -2.359451e-02, -4.99223e-02, 6.457818e-02, -8.417329e-02, 0.0, 0.0, 0.0),
    6: (-6.880553, -1.547665e-01, 7.877087e-02, -4.928846e-02, -1.142651e-01, 2.340331e-02, 8.391176e-02, -5.957121e-02),
    7: (-0.2013437, 4.677112e-02, 1.96259e-02, -2.873583e-02, 3.892953e-03, 2.578774e-03, 2.30593e-05, 4.291869e-06),
    8: (-1.019482, -1.60947e-01, 3.703774e-02, -5.941197e-04, -1.121737e-03, 1.887399e-05, 4.291904e-05, -4.626061e-06),
    9: (-2.352517, -1.314209e-01, 3.462338e-02, -3.618695e-03, -3.019371e-04, 6.447691e-05, 5.153162e-06, -1.152407e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8842378B2/example-6")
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
