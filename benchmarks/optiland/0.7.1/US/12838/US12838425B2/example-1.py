"""US12838425B2/example-1: camera lens, 14 elements, 24.72 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 24.72 / 1.44
HALF_FIELD = 37.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.181, 1.3, (1.69349, 50.8)),  # 1
    (23.707, 11.39, None),
    (-44.34, 1.21, (1.497, 81.5)),
    (38.487, 7.34, None),
    (48.142, 10.53, (1.76385, 48.5)),  # 5
    (-28.586, 1.3, (1.85478, 24.8)),
    (-70.693, 0.19, None),
    (52.079, 3.71, (2.00069, 25.5)),
    (7495.352, 1.3, None),
    (52.308, 1.29, (1.77047, 29.7)),  # 10
    (34.606, 9.12, None),
    (INF, 9.81, None),  # 12: stop
    (-24.759, 5.63, (1.497, 81.5)),
    (-15.0, 1.0, (1.77047, 29.7)),
    (-175.025, 0.59, None),  # 15
    (63.764, 7.59, (1.497, 81.5)),
    (-27.632, 1.1, None),
    (67.63, 7.39, (1.804, 46.5)),
    (-47.978, 2.0, None),
    (181.048, 7.22, (1.95375, 32.3)),  # 20
    (-34.114, 1.25, (1.77047, 29.7)),
    (54.736, 4.74, None),
    (-71.318, 1.19, (1.65412, 39.7)),
    (138.028, 2.75, (1.92286, 20.9)),
    (-500.035, 15.2, None),  # 25
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -5.65304e-06, 5.53536e-09, -3.00386e-11, 9.16452e-14, -2.01097e-16),
    19: (0.0, 6.31684e-06, 4.5168e-09, -2.25389e-11, 9.25935e-14, -1.87097e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12838425B2/example-1")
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
# From surface 25, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[24:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
