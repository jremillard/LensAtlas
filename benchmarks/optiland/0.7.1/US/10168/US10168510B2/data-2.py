"""US10168510B2/data-2: telephoto lens, 20 elements, 586.48 mm, f/4.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 586.48 / 4.13
HALF_FIELD = 2.11

ROWS = [  # radius, thickness, (index, Abbe number)
    (590.4, 13.65, (1.497, 81.5)),  # 1
    (-540.113, 0.35, None),
    (90.753, 18.21, (1.43875, 94.9)),
    (140.939, 16.47, None),
    (140.724, 13.04, (1.43875, 94.9)),  # 5
    (507.046, 5.0, None),
    (128.623, 14.37, (1.43875, 94.9)),
    (7925.27, 5.0, None),
    (7665.05, 4.6, (1.72916, 54.7)),
    (50.682, 17.6, (1.43875, 94.9)),  # 10
    (169.75, 7.24, None),
    (71.493, 10.27, (1.43875, 94.9)),
    (132.816, 11.63, None),
    (2810.602, 3.0, (1.497, 81.5)),
    (94.919, 50.65, None),  # 15
    (INF, 10.5, None),  # 16: stop
    (75.3, 2.0, (1.883, 40.8)),
    (39.936, 10.98, (1.51823, 58.9)),
    (-140.628, 2.15, None),
    (116.258, 7.57, (1.65412, 39.7)),  # 20
    (-45.607, 2.0, (1.883, 40.8)),
    (98.306, 5.16, None),
    (75.373, 5.06, (1.84666, 23.9)),
    (-54.47, 2.0, (1.883, 40.8)),
    (36.149, 3.91, None),  # 25
    (-138.09, 2.5, (1.883, 40.8)),
    (108.246, 3.54, None),
    (43.972, 9.51, (1.6134, 44.3)),
    (-36.501, 2.0, (1.59522, 67.7)),
    (69.973, 6.32, None),  # 30
    (58.673, 10.57, (1.6134, 44.3)),
    (-35.764, 0.1, (1.92286, 18.9)),
    (-52.939, 2.5, (1.59522, 67.7)),
    (-168.2, 2.5, None),
    (INF, 2.0, (1.51633, 64.1)),  # 35
    (INF, 59.28, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -8.49144e-09, -1.55397e-13, 0.0),
    9: (0.0, -3.65911e-08, -1.65327e-12, 0.0),
    20: (0.0, 1.99203e-06, 8.49947e-10, 2.1029e-12),
    28: (0.0, -2.90452e-06, 4.02307e-10, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10168510B2/data-2")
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
# From surface 34, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[33:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
