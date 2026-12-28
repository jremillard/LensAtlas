"""US7218455B2/example-1: camera lens, 7 elements, 5.7 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 5.7 / 2.86

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, -0.000239311, 3.18624e-06, -3.79914e-07, 8.92399e-09),
    10: (0.0, -0.00075749, 1.93278e-06, -1.2627e-06, 3.87595e-08),
    11: (0.0, 5.72216e-05, 1.0071e-05, -1.49039e-06, 6.24086e-08),
    15: (0.0, -0.000357224, -1.523e-05, 3.30159e-07, 4.26738e-08),
    16: (0.0, 0.000183707, -3.10891e-05, 1.41807e-06, 0.0),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.397, 0.8, (1.883, 40.805)),  # 1
    (12.619, 2.38, None),
    (INF, 10.8, (1.84666, 23.785)),
    (INF, 0.8, None),
    (INF, 1.2, (1.80611, 40.734)),  # 5
    (7.72, 1.277, None),
    (11.781, 2.42, (1.84666, 23.785)),
    (83.023, 15.015, None),
    (INF, 1.2, None),  # 9: stop
    (9.34, 2.98, (1.58313, 59.461)),  # 10
    (-12.556, 0.189, None),
    (23.184, 2.761, (1.883, 40.805)),
    (-5.745, 0.6, (1.68893, 31.161)),
    (5.289, 5.673, None),
    (-30.024, 2.4, (1.5247, 56.236)),  # 15
    (-10.101, 2.765, None),
    (INF, 1.9, (1.5168, 64.198)),
    (INF, 0.6, None),
    (INF, 0.7, (1.5168, 64.198)),
    (INF, 1.2299, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7218455B2/example-1")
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
