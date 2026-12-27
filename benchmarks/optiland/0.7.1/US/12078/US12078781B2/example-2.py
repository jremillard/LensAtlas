"""US12078781B2/example-2: camera lens, 9 elements, 30.57 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 30.57 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-32.9654, 1.5, (1.85135, 40.1)),  # 1
    (19.1002, 3.06, None),
    (16.3865, 2.73, (1.95906, 17.47)),
    (-360.9642, 3.0, None),
    (INF, 4.2, None),  # 5: stop
    (-13.6036, 1.44, (1.9515, 29.83)),
    (-15.0001, 0.5, None),
    (-39.4021, 1.0, (2.1042, 17.02)),
    (28.247, 7.08, (1.497, 81.54)),
    (-11.6921, 0.1, None),  # 10
    (6692.7887, 4.58, (1.755, 52.32)),
    (-15.0, 1.5, None),
    (32.7072, 0.7, (1.95375, 32.32)),
    (15.0, 13.09, None),
    (113.1282, 1.11, (1.90043, 37.37)),  # 15
    (15.1395, 4.83, (1.95906, 17.47)),
    (50.4888, 21.73, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, -0.017079, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.0068072e-03, -3.6616398e-05, 1.2347323e-06, -3.483193e-08, 6.8285102e-10, -7.7811635e-12, 3.8105512e-14),
    2: (0.0, 9.9896162e-04, -2.5848697e-05, 2.2701986e-07, 1.7965985e-08, -9.6820811e-10, 2.0457054e-11, -1.6440022e-13),
    6: (0.0, 2.7982966e-04, -4.0796298e-06, 4.969602e-07, -2.6345976e-08, 4.5499473e-10, 6.1790325e-13, -7.1075673e-14),
    7: (0.0, 4.9921244e-04, -2.3624885e-06, 4.1496694e-07, -1.823307e-08, 2.5057981e-10, 1.1272709e-12, -4.0739136e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12078781B2/example-2")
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
