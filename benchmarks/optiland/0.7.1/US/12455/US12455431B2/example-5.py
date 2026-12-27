"""US12455431B2/example-5: wide-angle lens, 8 elements, 7.557 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 7.557 / 2.88
HALF_FIELD = 46.247

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.472, 0.4, (1.497, 81.6)),  # 1
    (3.164, 3.39, None),
    (-5.114, 0.35, (1.59551, 39.2)),
    (7.737, 1.53, (1.883, 40.8)),
    (-7.814, 0.96, None),  # 5
    (INF, 1.02, None),  # 6: stop
    (7.875, 2.63, (1.59201, 67)),
    (-18.641, 0.42, None),
    (-30.537, 0.35, (1.75211, 25)),
    (8.499, 1.27, (1.85135, 40.1)),  # 10
    (-24.696, 1.7, None),
    (-52.424, 0.4, (1.86966, 20)),
    (24.787, 2.79, None),
    (35.85, 2.17, (1.6356, 23.9)),
    (-40.892, 0.5, None),  # 15
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.71, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.08566e-04, 3.53007e-06, -2.76678e-07, 0.0),
    8: (0.0, -2.16111e-03, 7.84238e-05, -8.06643e-07, 0.0),
    11: (0.0, 2.63801e-03, -1.9292e-05, 0.0, 0.0),
    14: (0.0, 6.847e-04, -1.65324e-05, 1.74589e-07, 0.0),
    15: (0.0, 5.07011e-04, -6.54251e-06, -1.5052e-07, 3.0517e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12455431B2/example-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
