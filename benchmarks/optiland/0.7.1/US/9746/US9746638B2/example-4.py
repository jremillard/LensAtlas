"""US9746638B2/example-4: camera lens, 14 elements, 1 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 1 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.64147, 0.105, (2.001, 29.13)),  # 1
    (2.14656, 0.003, None),
    (0.5388, 0.042, (1.43875, 94.94)),
    (0.26345, 0.188, None),
    (-0.45741, 0.033, (1.72825, 28.46)),  # 5
    (1.03499, 0.003, None),
    (1.26223, 0.075, (1.741, 52.64)),
    (-0.39336, 0.052, None),
    (-0.27505, 0.054, (1.80809, 22.76)),
    (2.55358, 0.003, None),  # 10
    (2.93989, 0.083, (1.95375, 32.32)),
    (-0.37976, 0.003, None),
    (1.38205, 0.033, (1.91082, 35.25)),
    (-21.92271, 0.003, None),
    (INF, 0.082, None),  # 15: stop
    (-2.45448, 0.033, (1.89286, 20.36)),
    (-0.91952, 0.033, (1.881, 40.14)),
    (0.77675, 0.018, None),
    (-7.55072, 0.033, (1.7432, 49.29)),
    (-2.09387, 0.635, None),  # 20
    (12.19384, 0.062, (1.43875, 94.94)),
    (-0.91498, 0.003, None),
    (1.66956, 0.033, (1.91082, 35.25)),
    (17.44372, 0.003, None),
    (0.76616, 0.074, (1.497, 81.54)),  # 25
    (-18.26309, 0.003, None),
    (0.82191, 0.033, (1.57501, 41.5)),
    (0.45841, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-812.12496, 1.0398805e+01, 7.6793003e+01, -4.9620868e+02, 1.5259945e+04),
    20: (-56.866557, 9.4325513e+00, 1.0577538e+02, -9.5967492e+02, 2.5827776e+04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9746638B2/example-4")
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
