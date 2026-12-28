"""US10551592B2/embodiment-3: miniature camera lens, 6 elements, 4.411 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.411 / 2.2
HALF_FIELD = 41.105

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (1.993, 0.514, (1.603, 65.44)),
    (28.969, 0.046, None),
    (6.075, 0.23, (1.6613, 20.37)),
    (3.136, 0.371, None),  # 5
    (-4.979, 0.23, (1.859, 22.73)),
    (-7.271, 0.226, None),
    (119.046, 0.519, (1.5352, 56.09)),
    (-18.777, 0.572, None),
    (19.529, 0.565, (1.5352, 56.09)),  # 10
    (-2.304, 0.831, None),
    (-1.683, 0.31, (1.5352, 56.09)),
    (7.173, 0.134, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.3564e-03, 6.1971e-03, -2.0694e-02, 7.4582e-03, 6.4695e-03, -5.1908e-03, 0.0),
    3: (0.0, 2.2825e-02, -2.8683e-02, 6.0479e-03, 8.304e-03, 7.1483e-03, -3.6621e-03, -3.2024e-03),
    4: (10.412, -1.0006e-03, -2.2453e-02, 1.7883e-02, 1.5787e-02, 2.4579e-04, -2.9443e-03, -1.8367e-03),
    5: (0.0, -4.038e-02, -7.2586e-03, -4.2222e-03, 1.068e-03, 6.8641e-03, 4.9981e-03, -4.0689e-03),
    6: (15.423, -1.8211e-02, 4.6284e-02, -1.4049e-02, 1.4166e-03, 1.2805e-03, 7.81e-05, 2.1328e-03),
    7: (32.603, -4.4335e-04, 6.4141e-02, 1.6942e-02, -1.4338e-02, 3.986e-03, -3.2571e-03, 2.0581e-03),
    8: (0.0, -8.0187e-02, 3.7429e-02, -1.0842e-03, -4.9808e-04, 3.3626e-04, -5.7462e-04, 2.0527e-04),
    9: (0.0, -8.3153e-02, 7.638e-03, -3.9577e-03, 2.4369e-03, -7.2882e-04, 2.0518e-05, 1.3371e-04),
    10: (-264.06, -1.8412e-02, 1.7968e-03, -2.7357e-03, 3.456e-04, -7.0819e-07, 1.1289e-06, 6.4211e-07),
    11: (-0.28542, 3.3957e-02, 2.907e-03, -1.9968e-03, 2.6451e-04, 3.1785e-06, 1.5099e-07, -4.333e-07),
    12: (-3.7723, -3.8754e-02, 6.7613e-03, 1.8162e-04, -6.0782e-05, -6.0171e-06, 1.1092e-06, -5.6538e-08),
    13: (4.186, -2.868e-02, 3.0943e-03, -2.595e-04, 1.0698e-05, -5.0497e-06, 7.9317e-07, -3.8422e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10551592B2/embodiment-3")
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
