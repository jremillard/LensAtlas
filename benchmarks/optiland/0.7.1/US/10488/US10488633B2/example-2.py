"""US10488633B2/example-2: miniature camera lens, 5 elements, 6.97 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -37.34243
STOP = 1
EPD = 6.97 / 2.4
HALF_FIELD = 38.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.64658, 1.62431, (1.5924, 68.37)),
    (-30.19768, 0.14912, None),
    (-41.49215, 0.6, (1.6397, 23.52)),
    (9.41985, 0.3854, None),  # 5
    (47.05954, 1.0, (1.535, 55.73)),
    (-181.2236, 0.68159, None),
    (4.51098, 1.0, (1.535, 55.73)),
    (4.07514, 0.83248, None),
    (6.79073, 1.54348, (1.535, 55.73)),  # 10
    (5.01645, 0.24553, None),
    (INF, 0.3, (1.5168, 64.17)),
    (INF, 0.54141, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.715704e-03, -4.360297e-04, -2.517281e-04, 7.146433e-05, -1.69482e-05, 0.0),
    3: (0.0, -6.876456e-03, -2.528722e-03, 1.94821e-03, -6.0602e-04, 5.087436e-05, 0.0),
    4: (0.0, 4.956749e-03, -6.990077e-04, 1.531199e-03, -3.432842e-04, 0.0, 0.0),
    5: (0.0, 8.354094e-03, 1.951586e-03, -3.58031e-04, 2.925723e-04, -3.10488e-05, 0.0),
    6: (0.0, -1.134513e-02, 1.061209e-03, 5.873748e-05, -2.576369e-04, 1.052375e-04, 0.0),
    7: (2913.770247, -1.874852e-02, 3.95528e-03, -7.931149e-04, 7.884854e-05, 3.139011e-06, 0.0),
    8: (0.0, -2.583957e-02, 3.005184e-03, -3.268004e-04, 5.828312e-06, 7.226639e-07, 0.0),
    9: (-0.955927, -2.271887e-02, 3.014968e-03, -2.936523e-04, 1.742106e-05, -4.976262e-07, 4.153938e-09),
    10: (0.0, -2.128337e-02, 8.993966e-04, 2.960764e-05, -1.970782e-06, 8.429869e-09, -4.98564e-11),
    11: (0.0, -1.427516e-02, 6.838593e-04, -2.29853e-05, -3.124829e-08, 4.435736e-09, 1.356162e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10488633B2/example-2")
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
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
