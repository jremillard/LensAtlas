"""US12535661B2/example-1: camera lens, 8 elements, 12.393 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 12.393 / 1.3
HALF_FIELD = 32.84

ROWS = [  # radius, thickness, (index, Abbe number)
    (-13.23, 0.65, (1.56732, 42.8)),  # 1
    (-556.432, 0.1, None),
    (12.115, 1.63, (2.001, 29.1)),
    (23.466, 1.6, None),
    (INF, -0.5, None),  # 5: stop
    (14.904, 2.4, (1.76802, 49.2)),
    (-23.793, 0.1, None),
    (91.141, 3.69, (1.83481, 42.7)),
    (-9.345, 0.46, (1.95906, 17.5)),
    (26.563, 0.86, None),  # 10
    (-51.0, 0.49, (1.51742, 52.4)),
    (11.704, 3.89, (2.001, 29.1)),
    (-30.167, 3.37, None),
    (-19.774, 1.2, (1.5311, 55.9)),
    (15.005, 0.88, None),  # 15
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.43, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.13433e-04, -1.86886e-07, -1.33697e-08, 0.0, 0.0),
    7: (0.0, 1.63863e-04, -1.05546e-06, -2.97841e-09, 0.0, 0.0),
    14: (0.0, -3.79721e-03, 8.71603e-05, -7.64087e-07, -1.93734e-08, 4.17224e-10),
    15: (0.0, -2.85274e-03, 7.79552e-05, -1.39826e-06, 1.42733e-08, -6.07417e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12535661B2/example-1")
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
