"""US12838425B2/example-2: camera lens, 15 elements, 27.62 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 27.62 / 1.24
HALF_FIELD = 34.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (84.764, 1.3, (1.60311, 60.6)),  # 1
    (27.757, 11.0, None),
    (-35.589, 1.21, (1.497, 81.5)),
    (46.961, 3.5, None),
    (54.948, 10.94, (1.76385, 48.5)),  # 5
    (-27.209, 1.3, (1.85478, 24.8)),
    (-234.377, 0.2, None),
    (209.866, 4.51, (2.00069, 25.5)),
    (-96.169, 0.2, None),
    (295.467, 3.76, (1.76385, 48.5)),  # 10
    (-123.342, 10.04, None),
    (INF, 10.03, None),  # 12: stop
    (-31.294, 2.0, (1.673, 38.3)),
    (43.809, 6.79, (1.8919, 37.1)),
    (-76.299, 5.0, None),  # 15
    (-42.414, 6.23, (1.43875, 94.7)),
    (-21.158, 1.0, (1.77047, 29.7)),
    (-35.162, 0.2, None),
    (35.666, 9.77, (1.43875, 94.7)),
    (-52.978, 0.2, None),  # 20
    (195.038, 4.44, (1.804, 46.5)),
    (-84.967, 1.45, None),
    (56.435, 5.11, (1.91082, 35.3)),
    (-165.698, 1.25, (1.77047, 29.7)),
    (28.523, 8.85, None),  # 25
    (-38.32, 1.2, (1.6516, 58.5)),
    (-57.201, 11.54, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, -9.08036e-06, 2.48605e-09, 4.53982e-12, 1.97345e-13, -2.97642e-16),
    22: (0.0, -5.91166e-07, 5.59824e-09, 4.96338e-12, 1.93055e-13, -2.48779e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12838425B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 27, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
