"""US11402608B2/table-1: camera lens, 11 elements, 83.33 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.33 / 1.46
HALF_FIELD = 14.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (-147.744, 3.0, (1.6134, 44.3)),  # 1
    (111.331, 1.5, None),
    (117.598, 7.46, (1.43875, 95)),
    (1219.409, 2.0, None),
    (210.888, 6.26, (1.8919, 37.1)),  # 5
    (1594.059, 0.5, None),
    (96.924, 10.45, (1.43875, 95)),
    (-302.032, 26.68, None),
    (50.644, 7.51, (1.8707, 40.7)),
    (107.717, 0.3, None),  # 10
    (34.996, 10.97, (1.43875, 95)),
    (221.948, 1.3, None),
    (259.438, 3.06, (1.673, 38.3)),
    (22.654, 8.88, None),
    (INF, 5.12, None),  # 15: stop
    (-38.068, 1.3, (1.64769, 33.8)),
    (29.772, 12.73, (1.8707, 40.7)),
    (-50.288, 2.0, (1.5927, 35.3)),
    (-131.642, 0.26, None),
    (281.928, 3.86, (1.7645, 49.1)),  # 20
    (-91.708, 37.97, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.497371, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.227e-06, -4.331e-09, -9.893e-13, 9.429e-15, -9.391e-18),
    21: (0.0, 1.03e-06, -4.435e-09, 3.861e-12, 5.68e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-1")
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
