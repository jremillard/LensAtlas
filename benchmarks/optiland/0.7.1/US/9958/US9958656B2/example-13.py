"""US9958656B2/example-13: wide-angle lens, 14 elements, 6.95 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 6.95 / 2.88
HALF_FIELD = 58.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (40.0, 2.5, (1.883, 40.8)),  # 1
    (22.53, 4.89, None),
    (27.243, 2.5, (1.883, 40.8)),
    (18.157, 2.79, None),
    (20.564, 2.5, (1.8061, 40.88)),  # 5
    (11.636, 11.44, None),
    (-73.513, 1.75, (1.497, 81.54)),
    (24.987, 4.2, (1.90366, 31.32)),
    (98.362, 29.0, None),
    (16.348, 3.72, (1.8061, 40.88)),  # 10
    (21.877, 6.8, None),
    (INF, 1.25, None),  # 12: stop
    (37.981, 0.95, (1.72, 46.02)),
    (26.359, 3.22, (1.497, 81.54)),
    (-15.49, 1.44, None),  # 15
    (-10.95, 0.8, (1.51633, 64.14)),
    (12.238, 2.98, (1.497, 81.54)),
    (170.879, 0.15, None),
    (20.681, 4.25, (1.437, 95.1)),
    (-17.74, 0.15, None),  # 20
    (112.166, 2.85, (1.497, 81.61)),
    (-18.752, 1.0, None),
    (-137.026, 0.8, (1.90366, 31.32)),
    (19.525, 1.64, None),
    (39.261, 4.13, (1.51633, 64.06)),  # 25
    (-34.524, 15.52, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 6.57195e-05, -5.09445e-07, 1.47888e-09, -1.69855e-12, 0.0),
    6: (-0.5, 7.32025e-05, -7.37876e-07, -3.81674e-10, 1.47076e-11, -4.50516e-14),
    10: (0.0, 4.79125e-05, 4.73335e-08, 7.67036e-09, -5.60898e-11, 0.0),
    11: (5.585, 2.36048e-05, -3.8429e-07, 1.77462e-08, -3.54139e-10, 0.0),
    21: (0.0, -8.24382e-05, -6.06057e-07, 4.46043e-09, 3.33433e-11, 0.0),
    22: (0.0, 1.56244e-05, -5.11423e-07, 7.02354e-09, 2.24911e-11, 0.0),
    25: (0.0, 4.75833e-06, -2.33909e-07, 8.62893e-10, 0.0, 0.0),
    26: (0.0, 2.88478e-05, -2.44406e-07, 7.6429e-10, -5.65104e-12, 3.44034e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9958656B2/example-13")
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
