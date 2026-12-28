"""US12242135B2/table-19: camera lens, 6 elements, 10.26 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.26 / 1.65
HALF_FIELD = 28.575

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.587, 2.54, (1.776, 49.6)),  # 1
    (61.414, 2.455, None),
    (-15.051, 0.75, (1.555, 45.4)),
    (6.43, 3.375, None),
    (9.849, 2.065, (1.888, 40.8)),  # 5
    (-19.357, 0.379, None),
    (INF, 1.613, None),  # 7: stop
    (-7.863, 0.845, (1.785, 24.5)),
    (11.594, 2.975, (1.735, 47.1)),
    (-7.346, 0.1, None),  # 10
    (86.66, 1.644, (1.576, 62.4)),
    (-33.583, 0.52, None),
    (INF, 0.4, (1.519, 64.2)),
    (INF, 0.562, None),
    (INF, 0.4, (1.519, 64.2)),  # 15
    (INF, 7.378, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.01462e-05, 1.03259e-06, 2.11703e-08, 1.23817e-10),
    2: (0.0, -1.06559e-04, 9.759e-07, 9.80144e-08, -1.31001e-09),
    11: (0.0, -1.15624e-03, -4.7036e-05, -4.73566e-07, 0.0),
    12: (2.0204, -6.15169e-04, -4.7779e-05, 9.05485e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12242135B2/table-19")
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
