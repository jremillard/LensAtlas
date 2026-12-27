"""US11215791B2/example-6: wide-angle lens, 6 elements, 2.77 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.77 / 2
HALF_FIELD = 60.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.35, (1.535, 55.66)),  # 1
    (5.2302, 0.4869, None),
    (INF, 0.02, None),  # 3: stop
    (3.0496, 0.2977, (1.661, 20.37)),
    (2.2765, 0.08, None),  # 5
    (5.9587, 0.615, (1.535, 55.66)),
    (-2.009, 0.02, None),
    (2.14, 0.25, (1.535, 55.66)),
    (2.15, 0.45, None),
    (-2.8022, 1.0427, (1.535, 55.66)),  # 10
    (-0.889, 0.015, None),
    (2.0709, 0.5199, (1.661, 20.37)),
    (0.8036, 0.7, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.7695, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 7.555365e-02, -3.029738e-02, 2.923552e-03, 9.306678e-04, -1.688129e-03, 3.472267e-04, 0.0, 0.0, 0.0),
    2: (0.0, 1.18559e-01, -2.443189e-02, -8.401158e-02, 1.461858e-01, -1.452087e-01, 4.39101e-02, 2.878904e-03, 0.0, 0.0),
    4: (0.0, -6.580203e-02, -1.761831e-01, 9.079433e-01, -3.099181e+00, 4.872636e+00, -3.038971e+00, 0.0, 0.0, 0.0),
    5: (0.0, -6.642254e-02, -7.588579e-02, -2.49785e-02, 4.837207e-01, -1.107974e+00, 1.061126e+00, -3.978602e-01, 0.0, 0.0),
    6: (0.0, -5.041525e-03, -9.229519e-02, 2.711255e-02, 1.759559e-01, -1.461813e-01, 3.638972e-02, 0.0, 0.0, 0.0),
    7: (-0.2960033, -4.401786e-02, -1.117402e-02, 2.210959e-02, -5.136807e-02, 3.38329e-02, 7.471816e-02, -1.071357e-01, 5.163625e-02, 0.0),
    8: (0.0, -1.022636e-01, -2.449497e-02, 5.40324e-02, -2.711429e-02, 2.728897e-02, -3.532458e-02, 2.000628e-02, -4.046704e-03, 0.0),
    9: (0.0, -6.217144e-02, -7.741381e-02, 9.076961e-02, -3.869055e-02, -3.006156e-04, 6.417734e-03, -2.263888e-03, 2.383916e-04, 0.0),
    10: (0.0, 1.120779e-01, -8.341637e-02, 6.017004e-02, -2.215987e-02, 4.552378e-03, -7.458277e-04, 1.105277e-04, -5.413468e-06, 0.0),
    11: (-3.501013, -2.758241e-02, -6.663734e-02, 1.174418e-01, -1.082467e-01, 6.296916e-02, -2.154652e-02, 4.182552e-03, -4.290407e-04, 1.684128e-05),
    12: (-0.8336476, -1.39678e-01, 3.136759e-02, -1.830323e-02, 8.406083e-03, -2.710261e-03, 5.183462e-04, -7.55463e-05, 5.808069e-06, 0.0),
    13: (-4.695607, -3.021344e-02, -1.28524e-02, 1.281773e-02, -5.709238e-03, 1.591781e-03, -2.871478e-04, 3.236058e-05, -2.069043e-06, 5.776456e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11215791B2/example-6")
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
