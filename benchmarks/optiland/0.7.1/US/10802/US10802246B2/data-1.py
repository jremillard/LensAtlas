"""US10802246B2/data-1: camera lens, 11 elements, 36 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 36 / 1.85
HALF_FIELD = 31.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (800.0, 1.0, (1.8081, 22.8)),  # 1
    (33.296, 1.92, None),
    (103.801, 3.11, (2.001, 29.1)),
    (-86.901, 4.09, None),
    (-47.674, 1.3, (1.51742, 52.4)),  # 5
    (17.367, 5.73, (1.90043, 37.4)),
    (777.674, 3.72, None),
    (INF, 3.62, None),  # 8: stop
    (64.497, 2.12, (1.6968, 55.5)),
    (-262.934, 3.56, None),  # 10
    (-35.963, 1.3, (1.58313, 59.4)),
    (-93.55, 0.13, None),
    (-84.988, 6.26, (1.883, 40.8)),
    (-12.701, 1.0, (1.85478, 24.8)),
    (135.0, 5.27, None),  # 15
    (800.0, 7.35, (1.90043, 37.4)),
    (-28.799, 0.95, None),
    (-109.518, 2.86, (1.6968, 55.5)),
    (-53.092, 11.79, None),
    (-29.766, 1.7, (1.5927, 35.3)),  # 20
    (-114.3, 11.669758, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -4.61997e-05, -9.22837e-08, -4.60687e-10, 1.65555e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10802246B2/data-1")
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
