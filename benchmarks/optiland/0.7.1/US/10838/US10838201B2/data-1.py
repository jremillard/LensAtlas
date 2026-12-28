"""US10838201B2/data-1: camera lens, 15 elements, 51.5 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.5 / 1.24
HALF_FIELD = 22.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.909, 8.39, (1.76802, 49.2)),  # 1
    (-68.211, 1.5, (1.738, 32.3)),
    (77.682, 0.2, None),
    (40.481, 6.87, (1.95375, 32.3)),
    (855.015, 0.2, None),  # 5
    (74.822, 1.4, (1.65412, 39.7)),
    (25.21, 6.56, None),
    (-1195.622, 1.2, (1.66565, 35.6)),
    (31.561, 4.14, (2.001, 29.1)),
    (75.602, 3.47, None),  # 10
    (INF, 3.09, None),  # 11: stop
    (-92.693, 7.53, (1.43875, 94.7)),
    (-21.093, 1.2, (1.72047, 34.7)),
    (349.334, 0.2, None),
    (55.42, 10.37, (1.76385, 48.5)),  # 15
    (-29.287, 1.3, (1.66565, 35.6)),
    (55.742, 0.71, None),
    (65.419, 8.32, (1.854, 40.4)),
    (-49.838, 1.0, None),
    (52.651, 10.03, (1.883, 40.8)),  # 20
    (-47.216, 1.5, (1.66565, 35.6)),
    (41.182, 7.53, None),
    (-48.251, 1.4, (1.6134, 44.3)),
    (151.332, 3.9, (1.854, 40.4)),
    (-163.746, 14.0, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.39341e-06, -4.81896e-10, 7.22917e-14, 2.22678e-17, 0.0),
    18: (0.0, -2.25923e-06, 8.73754e-10, -3.92386e-12, -8.48899e-18, 0.0),
    19: (0.0, 1.43503e-06, 8.01071e-10, -1.43275e-12, 0.0, 0.0),
    25: (0.0, 2.90301e-06, 2.73324e-10, 1.09277e-11, -1.31337e-14, 5.68359e-18),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10838201B2/data-1")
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
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
