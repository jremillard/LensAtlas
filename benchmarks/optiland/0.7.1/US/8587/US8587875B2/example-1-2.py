"""US8587875B2/example-1-2: camera lens, 7 elements, 5.15 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 5.15 / 2.7
HALF_FIELD = 38.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.872, 0.95, (1.883, 40.77)),  # 1
    (4.799, 2.3, None),
    (8.6689, 1.5, (2.0017, 20.65)),
    (14.5829, 14.6119, None),
    (INF, -0.5, None),  # 5: stop
    (6.1113, 1.35, (1.77377, 47.18)),
    (45.9826, 0.1, None),
    (5.0297, 1.7, (1.71999, 50.24)),
    (-60.1923, 0.4, (2.0033, 28.27)),
    (3.5398, 0.57, None),  # 10
    (17.9856, 1.15, (1.65844, 50.88)),
    (-18.6844, 4.804, None),
    (19.3972, 1.5, (1.603, 65.47)),
    (-40.7488, 2.2919, None),
    (INF, 0.21, (1.5168, 64.12)),  # 15
    (INF, 0.29, None),
    (INF, 0.5, (1.5168, 64.12)),
    (INF, 0.599802, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.0543, -1.028e-05, 2.6577e-07, 0.0, 0.0),
    2: (-0.8329, 2.8789e-04, 5.7992e-06, -1.236e-07, 2.9785e-09),
    6: (-0.8209, 2.7698e-04, 2.3058e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587875B2/example-1-2")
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
