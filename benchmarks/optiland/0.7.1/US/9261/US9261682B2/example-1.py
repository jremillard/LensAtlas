"""US9261682B2/example-1: camera lens, 16 elements, 40.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 40.8 / 2.88
HALF_FIELD = 14.775

ROWS = [  # radius, thickness, (index, Abbe number)
    (161.8625, 4.385, (1.48749, 70.23)),  # 1
    (-939.1645, 0.15, None),
    (73.772, 5.204, (1.497, 81.54)),
    (252.3629, 0.15, None),
    (76.4145, 2.5, (1.8, 29.84)),  # 5
    (47.9471, 1.555, None),
    (49.2297, 6.796, (1.497, 81.54)),
    (315.686, 1.0, None),
    (208.6397, 5.191, (1.91082, 35.25)),
    (-42.8331, 1.6, (1.697, 48.52)),  # 10
    (25.0886, 2.709, (1.92286, 18.9)),
    (32.7854, 4.591, None),
    (-36.2846, 1.5, (1.83481, 42.71)),
    (135.2384, 39.858, None),
    (INF, 1.25, None),  # 15: stop
    (29.9169, 4.096, (1.7432, 49.29)),
    (-9370.4409, 3.777, None),
    (39.8922, 5.573, (1.43875, 94.93)),
    (-32.629, 0.15, None),
    (84.7715, 1.4, (1.90366, 31.32)),  # 20
    (18.6481, 3.264, None),
    (48.7115, 3.498, (1.497, 81.54)),
    (-63.3717, 0.15, None),
    (24.4196, 3.565, (1.58313, 59.38)),
    (536.4898, 2.5, None),  # 25
    (-128.6809, 1.2, (1.7432, 49.29)),
    (16.0684, 6.127, None),
    (-137.3219, 1.2, (1.48749, 70.23)),
    (63.8881, 3.179, None),
    (56.6262, 4.565, (1.762, 40.1)),  # 30
    (-41.8597, 25.763, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 0.8, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 9.1265e-06, 4.0231e-08, 1.1599e-10),
    17: (0.0, 3.2233e-05, 5.2116e-08, 1.5473e-10),
    24: (0.0, 6.4394e-06, 1.5321e-08, 0.0),
    25: (0.0, -1.0054e-05, -3.1844e-09, 0.0),
    27: (-0.8643, 8.3394e-06, -5.1963e-09, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9261682B2/example-1")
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
# From surface 31, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[30:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
