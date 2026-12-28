"""US7463426B2/example-1: camera lens, 8 elements, 4.72 mm, f/2.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 4.72 / 2.51

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (-42.3949, 0.00014282, -1.19268e-06, 5.47717e-09, -2.94385e-12),
    12: (-2.05313, 0.000558921, 7.98734e-06, -3.86674e-06, 2.43428e-07),
    17: (0.546772, -0.000272057, 7.02856e-06, -6.64417e-07, 1.37919e-08),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.565, 5.2, (1.48749, 70.2)),  # 1
    (209.071, 0.9, None),
    (-50.484, 1.0, (1.85961, 40.3)),
    (9.037, 2.56, None),
    (INF, 8.0, (1.7725, 49.6)),  # 5
    (INF, 0.95, None),
    (-15.718, 0.5, (1.83481, 42.7)),
    (9.917, 0.46, None),
    (11.851, 1.9, (1.84666, 23.9)),
    (-24.411, 11.5, None),  # 10
    (INF, 0.5, None),  # 11: stop
    (5.968, 1.7, (1.6935, 53.2)),
    (-26.051, 0.12, None),
    (6.415, 1.6, (1.6968, 55.5)),
    (182.351, 0.5, (1.84666, 23.9)),  # 15
    (3.502, 6.87, None),
    (10.689, 2.0, (1.73077, 40.5)),
    (-34.695, 1.5, None),
    (INF, 1.25, (1.51633, 64.1)),
    (INF, 0.7979, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7463426B2/example-1")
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
    return lens


lens = build()
out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
