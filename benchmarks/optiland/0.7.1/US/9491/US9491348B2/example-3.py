"""US9491348B2/example-3: camera lens, 8 elements, 55.01 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 55.01 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (-44.195, 2.79, (1.64769, 33.8)),  # 1
    (45.156, 7.36, (1.8042, 46.5)),
    (-55.531, 0.4, None),
    (32.741, 1.6, (1.846663, 23.8)),
    (23.041, 5.78, (1.772501, 49.5)),  # 5
    (141.877, 3.5, None),
    (INF, 3.4, None),  # 7: stop
    (288.225, 1.0, (1.58913, 61.3)),
    (20.502, 3.48, None),
    (32.121, 2.56, (1.945945, 18)),  # 10
    (38.58, 10.23, None),
    (50.57, 10.0, (1.618806, 63.9)),
    (-40.06, 12.08, None),
    (-20.507, 1.2, (1.92286, 20.9)),
    (-39.587, 11.61, None),  # 15
    (INF, 2.0, (1.516798, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.33072e-06, -4.88693e-09, 2.62169e-11, -4.08685e-14),
    8: (0.0, -8.376e-06, 2.75129e-08, -4.52202e-11, -3.14848e-14),
    9: (0.0, -1.17002e-05, 2.97673e-08, -1.19407e-10, 1.62932e-13),
    12: (0.0, 2.99609e-06, -1.94234e-08, 1.08119e-10, -6.31321e-13),
    13: (0.0, -1.36175e-06, -4.43648e-08, 2.16698e-10, -7.93153e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9491348B2/example-3")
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
