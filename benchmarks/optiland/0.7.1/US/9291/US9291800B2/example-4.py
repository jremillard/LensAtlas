"""US9291800B2/example-4: wide-angle lens, 6 elements, 2 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2 / 1.85
HALF_FIELD = 59.91

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.048, 0.8, (1.72916, 54.7)),  # 1
    (5.418, 2.52, None),
    (6.75, 0.8, (1.55332, 71.7)),
    (2.058, 2.98, None),
    (19.995, 4.45, (2.00069, 25.5)),  # 5
    (-18.928, 2.24, None),
    (INF, 1.51, None),  # 7: stop
    (12.487, 2.34, (1.55332, 71.7)),
    (-3.752, 0.8, (1.92286, 18.9)),
    (-8.215, 0.1, None),  # 10
    (29.915, 2.89, (1.58313, 59.4)),
    (-3.987, 3.9, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.94531, -3.09257e-04, -1.06411e-04, 7.59464e-06, -2.37906e-07, 3.10972e-09),
    4: (-0.958691, 2.22709e-04, -3.93665e-04, 1.76771e-05, -3.48121e-07, 1.37046e-08),
    11: (-110.719, -2.05379e-03, -8.73467e-05, 1.10319e-06, -1.01202e-06, 6.39237e-09),
    12: (-3.2512, -3.44869e-03, 4.4233e-05, 3.41073e-06, -9.32801e-07, 1.92139e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9291800B2/example-4")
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
