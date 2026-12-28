"""US9541746B2/example-2: camera lens, 12 elements, 35.88 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 35.88 / 1.45
HALF_FIELD = 31.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (457.618, 2.5, (1.48749, 70.2)),  # 1
    (29.672, 13.41, None),
    (-158.058, 5.41, (1.85478, 24.8)),
    (-50.08, 6.07, None),
    (-31.714, 1.9, (1.84666, 23.9)),  # 5
    (-430.754, 0.2, None),
    (273.371, 5.58, (1.804, 46.6)),
    (-48.37, 0.2, None),
    (72.914, 8.05, (1.59282, 68.6)),
    (-41.408, 1.0, None),  # 10
    (173.58, 3.02, (1.80809, 22.8)),
    (-118.732, 1.5, (1.7725, 49.6)),
    (37.794, 11.93, None),
    (INF, 0.8, None),  # 14: stop
    (68.19, 5.3, (1.883, 40.8)),  # 15
    (-68.441, 0.2, None),
    (-202.162, 1.3, (1.51742, 52.4)),
    (26.334, 8.05, None),
    (-20.076, 1.5, (1.80809, 22.8)),
    (148.582, 6.08, (1.804, 46.6)),  # 20
    (-31.858, 0.15, None),
    (-1146.274, 5.77, (1.854, 40.4)),
    (-33.068, 38.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.33449e-06, -4.93317e-09, 2.6905e-11, -7.23479e-14, 5.90834e-17),
    13: (0.0, 2.06653e-06, 6.39602e-09, -4.30461e-11, 2.02219e-13, -3.25094e-16),
    23: (0.0, 3.42517e-06, -5.40713e-09, 3.19229e-11, -7.28895e-14, 6.22738e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541746B2/example-2")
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
