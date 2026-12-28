"""US11402608B2/table-25: camera lens, 12 elements, 83.42 mm, f/1.46. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 83.42 / 1.46
HALF_FIELD = 14.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-147.132, 3.0, (1.6134, 44.3)),  # 1
    (233.555, 0.92, None),
    (113.828, 11.14, (1.43875, 95)),
    (-365.542, 5.7, None),
    (253.825, 4.26, (1.883, 40.8)),  # 5
    (576.783, 0.5, None),
    (135.66, 7.47, (1.43875, 95)),
    (-930.489, 21.0, None),
    (46.11, 7.2, (1.8707, 40.7)),
    (91.063, 0.3, None),  # 10
    (37.527, 11.24, (1.43875, 95)),
    (209.981, 0.93, None),
    (235.883, 2.5, (1.673, 38.3)),
    (22.6, 8.82, None),
    (INF, 4.85, None),  # 15: stop
    (-41.129, 1.3, (1.673, 38.3)),
    (29.387, 8.51, (1.8919, 37.1)),
    (-76.459, 1.42, None),
    (-49.199, 1.3, (1.738, 32.3)),
    (34.581, 8.04, (1.83481, 42.7)),  # 20
    (-63.74, 0.25, None),
    (210.278, 3.53, (1.6935, 53.2)),
    (-132.75, 38.05, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.512891, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.01e-06, -7.022e-09, 7.043e-12, -5.523e-15, -4.109e-18),
    23: (0.0, 1.762e-06, -6.4e-09, 1.058e-11, -6.034e-15, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-25")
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
