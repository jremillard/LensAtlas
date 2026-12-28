"""US12222581B2/example-4: miniature camera lens, 5 elements, 3.71 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.71 / 2
HALF_FIELD = 39.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.36, None),  # 1: stop
    (1.2257, 0.6072, (1.535, 55.69)),
    (5.6229, 0.053, None),
    (11.1241, 0.2, (1.661, 20.37)),
    (3.4255, 0.3305, None),  # 5
    (-24.2005, 0.4, (1.614, 25.59)),
    (-35.3764, 0.431, None),
    (-7.3933, 0.477, (1.535, 55.69)),
    (-1.3509, 0.1968, None),
    (-6.8039, 0.5091, (1.535, 55.69)),  # 10
    (1.4085, 0.2, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.5759, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.644722, 1.998997e-02, 2.038249e-01, -7.225588e-01, 1.604142e+00, -2.034835e+00, 1.381998e+00, -4.515097e-01, 0.0, 0.0),
    3: (-14.73892, -4.81134e-02, -1.137164e+00, 6.461367e+00, -1.687005e+01, 2.391329e+01, -1.792248e+01, 5.547597e+00, 0.0, 0.0),
    4: (33.13859, -8.002167e-02, -8.911405e-01, 6.958445e+00, -1.996043e+01, 3.045276e+01, -2.42522e+01, 8.048227e+00, 0.0, 0.0),
    5: (7.778026, 6.901398e-03, -3.17036e-01, 3.999424e+00, -1.335909e+01, 2.416051e+01, -2.28259e+01, 9.765125e+00, 0.0, 0.0),
    6: (6.421644, -1.757343e-01, -1.624627e-01, 7.313763e-01, -2.079541e+00, 3.41466e+00, -3.286241e+00, 1.456672e+00, 0.0, 0.0),
    7: (-16.28317, -1.454269e-01, 1.278564e-01, -6.571175e-01, 1.655746e+00, -2.22027e+00, 1.561681e+00, -4.325525e-01, 0.0, 0.0),
    8: (-90.0, 5.130491e-02, -2.514247e-01, 1.491593e-01, 2.340949e-01, -5.852905e-01, 5.265645e-01, -2.346963e-01, 5.155298e-02, -4.449901e-03),
    9: (-5.729914, -4.198275e-02, -9.240765e-02, 1.367761e-01, -6.079051e-02, 2.27908e-02, -1.70111e-02, 8.525327e-03, -1.965272e-03, 1.678877e-04),
    10: (1.712568, -2.845923e-01, 9.318556e-02, 1.06505e-01, -9.938734e-02, 3.743269e-02, -7.643764e-03, 8.598517e-04, -4.715256e-05, 8.12714e-07),
    11: (-8.915158, -1.781813e-01, 1.287571e-01, -7.21833e-02, 2.987495e-02, -9.066304e-03, 1.912349e-03, -2.605403e-04, 2.036466e-05, -6.845785e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12222581B2/example-4")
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
