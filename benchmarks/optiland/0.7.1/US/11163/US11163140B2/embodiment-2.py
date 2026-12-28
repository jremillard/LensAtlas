"""US11163140B2/embodiment-2: miniature camera lens, 7 elements, 4.901 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.901 / 1.9
HALF_FIELD = 38.71

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.226, None),  # 1: stop
    (2.483, 0.418, (1.5439, 55.95)),
    (4.35, 0.275, None),
    (5.523, 0.615, (1.5439, 55.95)),
    (-5.195, 0.055, None),  # 5
    (12.873, 0.23, (1.6613, 20.37)),
    (3.424, 0.562, None),
    (-52.088, 0.445, (1.615, 25.92)),
    (-52.258, 0.471, None),
    (7.182, 0.484, (1.9515, 29.83)),  # 10
    (11.144, 0.479, None),
    (1.927, 0.437, (1.5672, 37.49)),
    (3.062, 0.387, None),
    (-6.048, 0.39, (1.9515, 29.83)),
    (6.048, 0.062, None),  # 15
    (INF, 0.21, (1.5168, 64.2)),
    (INF, 0.603, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.6597e-02, -9.0948e-03, -1.0645e-03, -9.9094e-04, -1.9767e-04, 1.8397e-04, 1.6772e-06),
    3: (0.0, -2.4523e-02, -8.8164e-03, 3.3433e-04, 1.448e-04, 6.775e-04, -2.4715e-04, 7.8086e-06),
    4: (0.0, -1.7829e-02, -1.0766e-03, 3.0476e-03, 1.5833e-03, -4.1567e-04, -2.5261e-05, 1.2529e-07),
    5: (0.0, -9.1427e-03, -4.3621e-03, 6.8121e-04, 4.7974e-04, 1.639e-04, 6.5936e-05, -1.9327e-05),
    6: (0.0, -3.1462e-02, 1.334e-02, -1.2381e-02, -1.3373e-03, 6.77e-03, -2.407e-03, 2.3666e-04),
    7: (0.0, -3.0029e-02, 1.8202e-02, -1.129e-02, -7.0784e-04, 4.783e-03, -1.8933e-03, 2.8181e-04),
    8: (0.0, -4.0869e-02, 3.8392e-02, -6.3402e-02, 6.2718e-02, -3.5056e-02, 9.7588e-03, -1.0446e-03),
    9: (0.0, -6.0323e-02, 3.9881e-02, -5.2763e-02, 3.7998e-02, -1.4877e-02, 2.8372e-03, -1.8849e-04),
    10: (0.0, -6.4795e-02, 7.6863e-02, -5.9693e-02, 2.307e-02, -4.9893e-03, 5.3451e-04, -1.9971e-05),
    11: (0.0, -1.1413e-01, 1.2427e-01, -8.0552e-02, 2.902e-02, -6.1382e-03, 7.1317e-04, -3.477e-05),
    12: (-1.1304, -1.4277e-01, 2.0468e-02, -1.3071e-02, 6.7944e-03, -1.6561e-03, 1.9833e-04, -9.4397e-06),
    13: (0.0, 7.5986e-03, -6.6557e-02, 3.6054e-02, -1.0152e-02, 1.5486e-03, -1.2236e-04, 3.9469e-06),
    14: (0.0, -5.2418e-03, 1.426e-02, -4.341e-03, 1.8359e-04, 6.4284e-05, -8.1129e-06, 2.7866e-07),
    15: (0.0, -6.1206e-02, 2.2872e-02, -5.6152e-03, 7.9459e-04, -6.4983e-05, 2.8666e-06, -5.2669e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11163140B2/embodiment-2")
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
