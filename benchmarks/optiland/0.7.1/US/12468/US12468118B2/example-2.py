"""US12468118B2/example-2: wide-angle lens, 15 elements, 10.101 mm, f/1.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 10.101 / 1.77
HALF_FIELD = 47.5937

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.2649, 1.3, (1.8042, 46.5)),  # 1
    (11.1465, 3.496, None),
    (10.3202, 2.6, (1.5338, 55.6)),
    (6.6667, 3.9467, None),
    (16.2972, 0.8, (1.59283, 68.6)),  # 5
    (9.8292, 3.3438, None),
    (INF, 0.7, (1.59349, 67)),
    (9.0944, 0.01, (1.56732, 42.8)),
    (9.0944, 6.0, (1.59605, 30.4)),
    (-69.9807, 0.9771, None),  # 10
    (34.56, 3.5, (1.75211, 25)),
    (92.7024, 2.4, None),
    (INF, 1.5, None),  # 13: stop
    (37.0798, 1.0, (2.001, 29.1)),
    (11.078, 0.01, (1.56732, 42.8)),  # 15
    (11.078, 6.3518, (1.55032, 75.5)),
    (-17.7127, 0.2, None),
    (27.2367, 6.611, (1.55332, 71.7)),
    (-15.0725, 1.1964, None),
    (64.594, 2.5323, (1.94595, 18)),  # 20
    (-29.2631, 0.01, (1.56732, 42.8)),
    (-29.2631, 0.6, (1.84666, 23.8)),
    (13.4692, 5.2129, None),
    (41.7642, 2.3719, (1.8481, 47.1)),
    (-171.1809, 10.43, None),  # 25
    (INF, 4.2, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.639282, -6.33076e-05, 6.46097e-07, -1.37477e-08, 1.58888e-10, -5.96355e-13),
    4: (-0.716748, -9.64329e-05, 7.9978e-07, -6.15563e-08, 9.76937e-10, -6.64285e-12),
    18: (0.0, -5.72968e-05, 2.40616e-07, -1.28042e-08, 1.77443e-10, -1.16431e-12),
    19: (0.0, 1.13409e-05, -1.79265e-09, -1.0868e-08, 1.43512e-10, -8.96872e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12468118B2/example-2")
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
