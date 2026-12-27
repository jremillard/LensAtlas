"""US10139588B2/example-1: camera lens, 11 elements, 12.307 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 12.307 / 1.85
HALF_FIELD = 24.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.79124, 1.533, (1.85026, 32.28)),  # 1
    (10.32952, 2.0, None),
    (24.16424, 2.0, (1.56867, 58.27)),
    (8.20996, 5.897, None),
    (26.81718, 4.944, (1.83481, 42.72)),  # 5
    (-14.93757, 1.01, (1.51742, 52.42)),
    (-2208.94041, 5.648, None),
    (-81.14054, 2.324, (1.713, 53.85)),
    (-24.91906, 1.01, (1.58144, 40.75)),
    (205.2588, 3.932, None),  # 10
    (INF, 2.576, None),  # 11: stop
    (21.82624, 3.338, (1.713, 53.85)),
    (-76.59268, 0.804, None),
    (30.06631, 1.132, (1.64769, 33.8)),
    (13.03395, 1.217, None),  # 15
    (INF, 3.94, (1.59522, 67.72)),
    (-8.985, 1.0, (1.80518, 25.43)),
    (-20.01899, 0.431, None),
    (31.79529, 2.475, (1.83481, 42.72)),
    (-612.26782, 13.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.649, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 3.7936801e-20, 5.3979799e-05, 1.2332743e-05, -3.1352893e-06, 1.079033e-07, -1.0822135e-07, -4.0678223e-08, 1.7356681e-08, 1.7051573e-09, -7.488792e-10, -3.4454668e-11, 1.6395034e-11, 3.8013376e-13, -1.9821116e-13, -2.2031011e-15, 1.2601411e-15, 5.2629584e-18, -3.2932877e-18),
    4: (0.0, -8.7378664e-19, -4.4609204e-04, 5.3901902e-04, -2.8685627e-04, 4.65773e-05, 1.429099e-05, -6.5877097e-06, 2.1170807e-07, 2.7345487e-07, -3.1055839e-08, -5.7850596e-09, 9.7702793e-10, 6.8663416e-11, -1.5462937e-11, -4.4350844e-13, 1.3003699e-13, 1.2384936e-15, -4.7070135e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139588B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
