"""US9753250B2/example-3: wide-angle lens, 11 elements, 22 mm, f/2.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 22 / 2.03
HALF_FIELD = 47.535

ROWS = [  # radius, thickness, (index, Abbe number)
    (43.278, 1.5, (1.48749, 70.23)),  # 1
    (13.009, 11.72, None),
    (6799.855, 1.5, (1.497, 81.54)),
    (42.755, 1.09, None),
    (149.037, 4.35, (1.85135, 40.1)),  # 5
    (-36.53, 0.15, None),
    (-73.84, 1.5, (1.58313, 59.38)),
    (49.054, 3.99, None),
    (-55.203, 1.5, (1.76182, 26.52)),
    (49.884, 4.48, (1.741, 52.64)),  # 10
    (-33.032, 0.15, None),
    (81.226, 5.15, (1.59282, 68.63)),
    (-22.609, 1.0, None),
    (INF, 4.0, None),  # 14: stop
    (57.475, 1.2, (1.58313, 59.38)),  # 15
    (21.666, 7.06, None),
    (56.847, 5.7, (1.59282, 68.63)),
    (-25.342, 0.15, None),
    (271.005, 2.09, (1.8061, 40.92)),
    (-68.583, 1.5, (1.68893, 31.07)),  # 20
    (30.211, 19.72, None),
    (INF, 2.5, (1.51633, 64.14)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -3.94194e-05, 6.49186e-08, -1.59734e-10),
    8: (0.0, 1e-05, 1.36684e-07, -2.61963e-10),
    15: (0.0, 2.02843e-06, -9.02456e-08, 0.0),
    16: (0.0, 7.51564e-06, -8.34159e-08, 0.0),
    19: (0.0, -1.56339e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9753250B2/example-3")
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
