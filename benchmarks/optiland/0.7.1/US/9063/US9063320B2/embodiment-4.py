"""US9063320B2/embodiment-4: miniature camera lens, 6 elements, 7.5 mm. Optiland 0.7.1.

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
    (3.257, 1.42, (1.544, 56.11)),  # 1
    (-137.671, 0.18, None),  # 2: stop
    (7.944, 0.6, (1.651, 21.54)),
    (3.35, 0.529, None),
    (-36.24, 0.55, (1.544, 56.11)),  # 5
    (-30.39, 0.04, None),
    (9.407, 0.746, (1.544, 56.11)),
    (15.638, 0.644, None),
    (-9.571, 1.6, (1.531, 55.75)),
    (-1.719, 0.203, None),  # 10
    (-17.662, 0.9, (1.544, 56.11)),
    (1.974, 0.555, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.3, None),
    (INF, 0.5, (1.517, 64.2)),  # 15
    (INF, 0.521, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.633e-04, 1.9199e-04, 1.4364e-05, 8.6656e-06, 0.0, 0.0),
    2: (0.0, -3.3119e-03, 4.371e-03, -1.0035e-03, 6.6622e-05, 0.0, 0.0),
    3: (0.0, -2.3187e-02, 9.9779e-03, -2.4587e-03, 1.8368e-04, 0.0, 0.0),
    4: (0.0, -2.4132e-02, 8.4223e-03, -1.9513e-03, 1.8146e-04, 0.0, 0.0),
    7: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    8: (0.0, -9.165e-03, -3.1691e-05, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.8954e-03, 1.1601e-04, -5.8395e-04, 1.1353e-04, -1.029e-05, 0.0),
    10: (-4.4971, -1.4747e-02, 2.2788e-03, -3.8762e-04, 3.2274e-05, -2.987e-07, 0.0),
    11: (-651.12, -1.5498e-02, 9.3667e-04, 3.3879e-05, -3.4688e-06, 6.3697e-08, 0.0),
    12: (-7.4259, -1.0789e-02, 1.1325e-03, -1.0702e-04, 6.1849e-06, -2.089e-07, 3.3683e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9063320B2/embodiment-4")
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
