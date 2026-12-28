"""US11256071B2/example-3: camera lens, 15 elements, 51.18 mm, f/1.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 51.18 / 1.24
HALF_FIELD = 22.92

ROWS = [  # radius, thickness, (index, Abbe number)
    (78.899, 8.9, (1.804, 46.6)),  # 1
    (-67.718, 1.64, (1.68893, 31.1)),
    (47.472, 0.2, None),
    (40.92, 7.47, (2.001, 29.1)),
    (1429.704, 0.4, None),  # 5
    (72.656, 1.4, (1.6134, 44.3)),
    (24.711, 6.8, None),
    (-324.647, 5.8, (1.91082, 35.3)),
    (-31.915, 1.9, (1.738, 32.3)),
    (298.008, 3.1, None),  # 10
    (INF, 2.9, None),  # 11: stop
    (-63.639, 9.2, (1.497, 81.5)),
    (-19.466, 1.29, (1.738, 32.3)),
    (-73.147, 0.44, None),
    (307.461, 7.29, (1.76385, 48.5)),  # 15
    (-33.624, 1.28, (1.66565, 35.6)),
    (109.612, 1.79, None),
    (244.351, 7.96, (1.883, 40.8)),
    (-42.656, 1.0, None),
    (52.456, 8.77, (1.883, 40.8)),  # 20
    (-63.325, 1.54, (1.59551, 39.2)),
    (37.881, 7.14, None),
    (-60.219, 1.21, (1.673, 38.1)),
    (84.63, 4.8, (1.804, 46.6)),
    (-271.123, 14.78, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.87321e-06, -2.04579e-09, 5.76182e-12, -1.07978e-14, 8.19265e-18),
    18: (0.0, -1.48368e-06, 1.04147e-08, -6.04874e-11, 1.7441e-13, -1.93793e-16),
    25: (0.0, 2.137e-06, 1.42005e-08, -5.68578e-11, 1.36417e-13, -1.25415e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256071B2/example-3")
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
