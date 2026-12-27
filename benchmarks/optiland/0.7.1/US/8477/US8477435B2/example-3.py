"""US8477435B2/example-3: miniature camera lens, 4 elements, 4.78 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.78 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.411, 0.861, (1.5247, 56.2)),
    (-7.24, 0.05, None),
    (17.416, 0.3683, (1.6142, 26)),
    (1.68, 0.35, None),  # 5
    (-3.308, 0.5945, (1.5247, 56.2)),
    (-3.364, 0.1068, None),
    (234.698, 1.3743, (1.5247, 56.2)),
    (-50.369, 0.4, None),
    (INF, 0.3, (1.51633, 64.12)),  # 10
    (INF, 1.0069, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.7124973, -3.340274e-02, -3.029348e-02, 6.979722e-02, -9.045849e-02, 0.0, 0.0, 0.0),
    3: (69.83134, 2.332465e-03, 3.712007e-01, -3.32791e-01, -7.740465e-02, 0.0, 0.0, 0.0),
    4: (0.0, -8.121136e-02, 2.083994e-01, 1.57126e-01, -6.573071e-01, 0.0, 0.0, 0.0),
    5: (-0.9757836, -6.636112e-02, 3.116588e-01, -1.762056e-01, -3.366125e-02, 0.0, 0.0, 0.0),
    6: (0.0, -8.748924e-03, 1.037168e-01, -3.758805e-03, -2.285585e-02, -4.064712e-02, -2.194039e-02, 2.286998e-02),
    7: (-2.737729, 4.928961e-02, 3.065535e-02, -4.016071e-03, -4.828806e-03, -1.72635e-03, -1.815072e-04, 2.997076e-04),
    8: (0.0, -2.008279e-02, 4.399177e-03, -2.38779e-03, 6.590908e-04, 5.220571e-04, 5.283383e-05, -1.068386e-04),
    9: (-1000.0, -1.844311e-02, -1.172968e-02, 3.852888e-03, -5.876908e-04, -5.598068e-05, 1.371329e-05, -4.07082e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8477435B2/example-3")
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
