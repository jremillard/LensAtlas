"""US12669702B2/example-1: camera lens, 15 elements, 24.36 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 24.36 / 1.44
HALF_FIELD = 41.61

ROWS = [  # radius, thickness, (index, Abbe number)
    (268.127, 1.2, (1.618, 63.4)),  # 1
    (25.391, 10.49, None),
    (-27.729, 1.0, (1.497, 81.5)),
    (58.394, 2.18, None),
    (4572.062, 10.07, (1.72916, 54.7)),  # 5
    (-20.881, 1.2, (1.64769, 33.8)),
    (-52.141, 0.15, None),
    (93.762, 2.47, (2.0509, 26.9)),
    (-2255.545, 6.42, None),
    (50.628, 3.33, (1.497, 81.5)),  # 10
    (213.01, 1.0, None),
    (36.449, 7.37, (1.497, 81.5)),
    (-86.7, 0.15, None),
    (52.111, 1.3, (1.77047, 29.7)),
    (31.825, 4.8, None),  # 15
    (INF, 6.41, None),  # 16: stop
    (-35.175, 5.46, (1.43875, 94.7)),
    (-15.761, 1.0, (1.72047, 34.7)),
    (-108.234, 0.15, None),
    (35.518, 7.83, (1.497, 81.5)),  # 20
    (-28.098, 0.15, None),
    (-10000.0, 3.72, (1.854, 40.4)),
    (-39.933, 1.0, None),
    (53.749, 1.0, (1.72047, 34.7)),
    (27.162, 6.72, None),  # 25
    (-29.555, 1.0, (1.5927, 35.3)),
    (35.766, 6.29, (2.001, 29.1)),
    (-255.727, 12.72, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -2.6316e-05, -2.8284e-08, -1.20483e-10, 7.73278e-13),
    23: (0.0, -5.94014e-06, -2.2533e-08, -2.39058e-11, 5.34837e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12669702B2/example-1")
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
