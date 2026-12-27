"""US12386162B2/example-17: camera lens, 12 elements, 36.05 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 36.05 / 1.85
HALF_FIELD = 31.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-500.0, 2.0, (1.5927, 35.3)),  # 1
    (27.30135, 8.716, None),
    (60.4632, 3.84, (1.94594, 18)),
    (220.11217, 9.742, None),
    (-29.41908, 1.659, (1.77377, 47.2)),  # 5
    (-33.35969, 1.884, None),
    (47.17368, 10.592, (1.76801, 49.2)),
    (-60.9701, 0.2, None),
    (27.06671, 6.869, (1.59319, 67.9)),
    (-38.4061, 1.5, (1.69895, 30.1)),  # 10
    (22.53254, 3.899, None),
    (INF, 5.722, None),  # 12: stop
    (INF, 2.7, None),
    (-20.48042, 1.1, (1.64769, 33.7)),
    (-452.00052, 0.648, None),  # 15
    (80.79578, 4.788, (1.77377, 47.2)),
    (-31.41145, 0.568, None),
    (-137.97943, 6.4, (1.49782, 82.6)),
    (-21.82018, 2.5, None),
    (-72.37319, 4.704, (1.94594, 18)),  # 20
    (-25.72015, 1.9, (1.80518, 25.4)),
    (-96.08935, 2.66, None),
    (-34.82473, 1.9, (1.64769, 33.7)),
    (INF, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.02986e-07, 4.20882e-09, -1.01963e-11, 2.17897e-14),
    7: (0.0, -2.57635e-07, 3.44388e-09, -9.56027e-12, 7.45193e-15),
    16: (0.0, -2.53184e-06, 4.68537e-08, -1.77268e-11, -7.02284e-13),
    17: (0.0, 2.23902e-05, 1.94868e-08, 4.29642e-10, -1.80787e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-17")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
