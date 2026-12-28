"""US11269162B2/embodiment-1: miniature camera lens, 7 elements, 6.269 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.269 / 1.9
HALF_FIELD = 31.995

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.617, 0.572, (1.5439, 55.95)),
    (4.825, 0.251, None),
    (3.733, 0.669, (1.5439, 55.95)),
    (18.024, 0.067, None),  # 5
    (73.551, 0.23, (1.6713, 19.24)),
    (10.271, 0.279, None),
    (-655.418, 0.932, (1.7174, 29.5)),
    (-6.374, 0.304, None),
    (-3.995, 0.87, (1.6713, 19.24)),  # 10
    (-14.36, 0.324, None),
    (6.286, 1.42, (1.5672, 37.49)),
    (3.558, 0.439, None),
    (-4.102, 0.39, (1.7174, 29.5)),
    (-5.015, 0.001, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.616, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.0911e-02, -3.9632e-03, -7.5012e-04, -4.5993e-04, -7.1235e-08, 7.6848e-05, -9.7891e-06),
    3: (0.0, -3.0537e-02, -4.2368e-03, 1.2311e-03, -4.5339e-04, 6.2129e-04, -2.4629e-04, 3.2446e-05),
    4: (0.0, -2.3786e-02, 2.0386e-04, 3.0141e-03, 1.329e-03, -4.1612e-04, -4.5826e-05, 1.6804e-05),
    5: (0.0, -1.0947e-02, -3.0775e-03, 1.1064e-03, 2.744e-04, -2.3206e-05, 2.7927e-05, -8.6781e-06),
    6: (0.0, 1.2825e-02, -8.102e-03, -2.3709e-02, 2.3682e-02, -9.2083e-03, 1.8087e-03, -1.4933e-04),
    7: (0.0, 1.6482e-02, -1.6512e-02, -2.2072e-02, 2.1404e-02, -5.8715e-03, 3.9777e-04, 4.956e-05),
    8: (0.0, -1.1341e-02, -4.1577e-03, -8.1992e-03, -1.5432e-03, 7.0717e-03, -3.1499e-03, 4.2949e-04),
    9: (0.0, -5.0867e-03, 4.5733e-03, -1.0396e-02, -6.5611e-04, 4.5671e-03, -1.8903e-03, 2.4287e-04),
    10: (0.0, -5.119e-03, 3.1786e-02, -3.8738e-02, 1.3403e-02, -1.4274e-03, -1.307e-04, -7.4502e-06),
    11: (0.0, -6.7832e-02, 8.072e-02, -4.7987e-02, 1.6069e-02, -3.1966e-03, 3.5808e-04, -1.7252e-05),
    12: (-0.38602, -1.3848e-01, 7.839e-02, -3.2704e-02, 8.7318e-03, -1.5707e-03, 1.8099e-04, -9.505e-06),
    13: (0.0, -6.6812e-02, 2.3963e-02, -6.0098e-03, 9.6157e-04, -9.6134e-05, 5.3136e-06, -1.2307e-07),
    14: (0.0, 5.7282e-02, -1.7118e-02, 3.7174e-03, -5.0507e-04, 4.0714e-05, -1.8193e-06, 3.502e-08),
    15: (0.0, 5.9315e-02, -1.8662e-02, 3.343e-03, -3.5728e-04, 2.3099e-05, -8.5603e-07, 1.4103e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11269162B2/embodiment-1")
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
