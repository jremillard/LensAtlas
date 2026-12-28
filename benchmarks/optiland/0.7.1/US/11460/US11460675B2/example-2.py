"""US11460675B2/example-2: miniature camera lens, 8 elements, 6.69 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.69 / 2
HALF_FIELD = 40.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.655, None),  # 1: stop
    (2.585, 0.827, (1.5445, 56.4)),
    (5.434, 0.022, None),
    (3.495, 0.191, (1.6707, 19.2)),
    (2.775, 0.125, None),  # 5
    (5.143, 0.513, (1.5445, 56.4)),
    (9.392, 0.482, None),
    (103.655, 0.364, (1.5445, 56.4)),
    (-121.714, 0.419, None),
    (-9.853, 0.26, (1.6707, 19.2)),  # 10
    (-19.471, 0.411, None),
    (-7.766, 0.49, (1.5348, 55.7)),
    (-6.933, 0.079, None),
    (2.628, 0.563, (1.5348, 55.7)),
    (4.155, 1.149, None),  # 15
    (4.228, 0.519, (1.5348, 55.7)),
    (1.997, 0.4, None),
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.751, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6055, 3.707e-03, 4.939e-03, -1.378e-04, -6.307e-03, 8.227e-03, -4.96e-03, 1.616e-03, -2.732e-04, 1.862e-05),
    3: (0.0, -2.657e-02, 4.692e-02, -3.56e-02, 8.792e-03, 8.27e-03, -8.509e-03, 3.506e-03, -7.266e-04, 6.152e-05),
    4: (-2.21, -4.833e-02, 5.141e-02, -4.288e-02, 1.431e-02, 6.598e-03, -8.405e-03, 3.496e-03, -6.994e-04, 5.696e-05),
    5: (-2.127, -1.1e-02, 1.224e-02, -3.182e-02, 5.815e-02, -6.385e-02, 4.277e-02, -1.696e-02, 3.637e-03, -3.21e-04),
    6: (0.0, 1.704e-02, -1.715e-02, 3.027e-02, -2.228e-02, 3.25e-03, 6.584e-03, -4.789e-03, 1.32e-03, -1.315e-04),
    7: (0.0, -6.58e-03, 2.696e-02, -5.781e-02, 7.272e-02, -5.156e-02, 1.905e-02, -2.154e-03, -6.645e-04, 1.674e-04),
    8: (0.0, -3.435e-02, 4.811e-03, -1.34e-02, 1.362e-02, -9.216e-03, 1.266e-03, 2.1e-03, -1.176e-03, 1.905e-04),
    9: (0.0, -4.149e-02, 1.581e-02, -1.153e-02, -6.7e-03, 1.908e-02, -1.663e-02, 7.505e-03, -1.75e-03, 1.674e-04),
    10: (0.0, -1.03e-01, 4.816e-02, -1.936e-02, -1.15e-03, 7.022e-03, -3.996e-03, 1.01e-03, -1.018e-04, 4.444e-07),
    11: (0.0, -9.36e-02, 5.02e-02, -2.636e-02, 4.923e-03, 3.369e-03, -2.486e-03, 6.969e-04, -9.276e-05, 4.88e-06),
    12: (0.0, 4.68e-02, 8.131e-04, -1.411e-02, 8.019e-03, -2.637e-03, 5.729e-04, -8.153e-05, 6.783e-06, -2.44e-07),
    13: (0.0, 1.339e-02, 1.446e-02, -9.965e-03, 2.445e-03, -2.294e-04, -1.666e-05, 6.11e-06, -5.5e-07, 1.74e-08),
    14: (-1.836, -3.024e-02, 1.073e-02, -6.608e-03, 2.215e-03, -4.587e-04, 5.899e-05, -4.487e-06, 1.837e-07, -3.121e-09),
    15: (0.0, -5.719e-03, -2.19e-03, -1.52e-03, 7.356e-04, -1.544e-04, 1.813e-05, -1.209e-06, 4.267e-08, -6.211e-10),
    16: (-1.992, -1.008e-01, 3.104e-02, -7.601e-03, 1.256e-03, -1.31e-04, 8.55e-06, -3.398e-07, 7.545e-09, -7.197e-11),
    17: (-6.003, -4.582e-02, 1.247e-02, -2.671e-03, 3.714e-04, -3.271e-05, 1.819e-06, -6.214e-08, 1.195e-09, -9.982e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460675B2/example-2")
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
