"""US9442277B1/embodiment-3: wide-angle lens, 7 elements, 2.603 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.603 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.802, 0.728, (1.957, 13.8)),  # 1
    (4.912, 1.533, None),
    (5.221, 0.743, (1.695, 49.1)),
    (2.238, 2.852, None),
    (-65.14, 2.8, (1.877, 17.4)),  # 5
    (-6.669, 2.893, None),
    (INF, 0.1, None),  # 7: stop
    (13.11, 1.0, (1.758, 29.3)),
    (-9.128, 1.311, None),
    (-18.048, 0.7, (1.873, 15)),  # 10
    (3.65, 2.397, (1.625, 59.3)),
    (-9.113, 0.1, None),
    (6.694, 2.759, (1.487, 70.4)),
    (-65.342, 1.527, None),
    (INF, 0.5, (1.517, 64.2)),  # 15
    (INF, 1.076, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.6091, -1.471e-03, -1.55e-04, 4.564e-06, -1.5234e-08, 1.5888e-09, 0.0, 0.0),
    4: (-0.71276, -8.7625e-04, -4.4837e-04, -6.1467e-06, -2.1757e-06, 1.6854e-07, 0.0, 0.0),
    5: (109.92, -9.5594e-04, -8.1392e-06, -8.9345e-06, -3.0498e-07, 2.1511e-09, 0.0, 0.0),
    6: (-0.6374, -2.6332e-04, -5.6309e-05, 6.462e-07, -5.084e-08, 1.4625e-10, 0.0, 0.0),
    13: (-2.3443, 1.1968e-04, -4.0779e-05, -2.7012e-06, 2.6345e-07, 4.7623e-09, 1.021e-10, -1.8913e-12),
    14: (5.0867, 1.2028e-03, -1.1506e-04, -6.4554e-06, 4.4044e-07, -4.885e-11, 4.8662e-11, 8.4777e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9442277B1/embodiment-3")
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
