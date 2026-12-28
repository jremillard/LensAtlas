"""US7177094B2/example-15: camera lens, 10 elements, 3.252 mm, f/2.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 3.252 / 2.71
HALF_FIELD = 32.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.1048, 0.7, (1.8061, 40.92)),  # 1
    (5.9446, 1.7, None),
    (INF, 6.8, (1.8061, 40.92)),
    (INF, 0.25, None),
    (-15.8755, 1.2, (1.7725, 49.6)),  # 5
    (-7.9342, 0.2, None),
    (-5.4811, 0.7, (1.57099, 50.8)),
    (6.5, 1.3, (1.80518, 25.42)),
    (21.9926, 9.7512, None),
    (INF, 0.0, None),  # 10: stop
    (3.8249, 1.8, (1.7432, 49.34)),
    (8.7, 0.7, (1.84666, 23.78)),
    (3.5665, 0.5, None),
    (14.6834, 1.3, (1.72916, 54.68)),
    (-14.3114, 1.09986, None),  # 15
    (7.2299, 1.05, (1.48749, 70.23)),
    (37.5176, 2.0, None),
    (INF, 2.6655, None),
    (-39.6012, 0.7, (1.84666, 23.78)),
    (10.0, 1.2, (1.7432, 49.34)),  # 20
    (-17.1302, 0.7, None),
    (INF, 0.6, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -2.5409e-04, -1.8273e-05, -3.9239e-07),
    11: (0.0, -1.0303e-03, -2.5041e-05, -5.4268e-06),
    21: (0.0, 7.1492e-04, 3.4398e-04, -3.5902e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7177094B2/example-15")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
