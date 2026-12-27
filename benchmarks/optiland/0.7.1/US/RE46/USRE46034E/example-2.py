"""USRE46034E/example-2: miniature camera lens, 5 elements, 3.899 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.899 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.604, 0.55, (1.5247, 56.2)),
    (-8.437, 0.15, None),
    (-3.456, 0.3, (1.6142, 26)),
    (-18.051, 0.28, None),  # 5
    (-1.948, 0.28, (1.585, 29)),
    (-4.589, 0.3, None),
    (3.916, 0.8, (1.5247, 56.2)),
    (-1.597, 0.25, None),
    (-2.618, 0.33, (1.5247, 56.2)),  # 10
    (3.256, 0.3, None),
    (INF, 0.15, (1.51633, 64.12)),
    (INF, 1.0397, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1439472, 2.032875e-02, -1.399217e-02, 0.0, 0.0),
    3: (1.913498, 4.854973e-03, -1.585207e-02, 0.0, 0.0),
    5: (252.1344, -2.59141e-02, 3.798179e-03, 0.0, 0.0),
    6: (-3.165513, -7.669636e-03, -4.014852e-02, 5.980691e-03, 3.235352e-02),
    7: (-3.8038, 1.097028e-03, 1.770991e-02, 1.736123e-02, 1.453023e-02),
    8: (-56.18736, -3.829839e-02, -1.530875e-02, -3.059261e-03, 4.242948e-04),
    9: (0.08069668, 1.050962e-01, -4.000834e-02, 1.262215e-02, -9.911318e-05),
    10: (2.019736, 4.417573e-02, -3.888932e-02, 1.333875e-02, -4.117009e-03),
    11: (0.8429077, -9.283294e-02, 9.981823e-03, -1.869262e-03, -4.558872e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("USRE46034E/example-2")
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
