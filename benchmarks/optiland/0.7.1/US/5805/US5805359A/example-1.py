"""US5805359A/example-1: camera lens, 8 elements, 28.25 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.25 / 2.85

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    3: (0.0, -2.0326e-05, -9.7541e-08, 1.8268e-10, -1.9504e-12),
    13: (0.0208, -5.3251e-05, 1.068e-06, -1.0632e-08, 4.8187e-11),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.7477, 2.0, (1.52249, 59.79)),  # 1
    (20.2273, 13.505, None),
    (31.8802, 2.2, (1.7725, 49.6)),
    (17.356, 0.626, None),
    (17.947, 5.0, (1.7725, 49.6)),  # 5
    (-18.0589, 0.85, (1.58267, 46.33)),
    (61.2202, 3.461, None),
    (INF, 3.46, None),  # 8: stop
    (-175.6281, 2.0, (1.623645, 36.54)),
    (30.8634, 5.362, (1.744, 44.79)),  # 10
    (-10.2656, 2.749, (1.80518, 25.48)),
    (-21.9822, 12.771, None),
    (-12.5639, 1.65, (1.48749, 70.21)),
    (-28.6432, 9.8703, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5805359A/example-1")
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
