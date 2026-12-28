"""US7940478B2/example-1-6: camera lens, 5 elements, 14.26 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.26 / 2.91
HALF_FIELD = 31.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.7469, 0.9, (1.6779, 54.89)),  # 1
    (4.6799, 0.45, None),
    (5.8268, 1.85, (1.816, 46.62)),
    (14.7269, 0.35, None),
    (INF, 1.95, None),  # 5
    (INF, 1.6575, None),  # 6: stop
    (INF, 1.45, None),
    (-4.7008, 0.9, (1.8081, 22.76)),
    (-19.5674, 3.05, (1.816, 46.62)),
    (-6.81, 0.2, None),  # 10
    (20.7908, 3.1, (1.6691, 55.42)),
    (-24.7647, 8.1725, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.5, None),
    (INF, 1.87, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
    (INF, 0.7, (1.51633, 64.14)),
    (INF, 0.495178, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.0342, 2.1291e-03, -2.5886e-05, 2.207e-06, -5.3593e-08),
    12: (-8.3551, 6.0709e-05, 1.2096e-08, 2.7737e-09, -5.6169e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7940478B2/example-1-6")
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
