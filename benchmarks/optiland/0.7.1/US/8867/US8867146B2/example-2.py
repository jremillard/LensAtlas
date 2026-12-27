"""US8867146B2/example-2: camera lens, 5 elements, 36.05 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 36.05 / 2.92
HALF_FIELD = 31.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.846, 2.2, (1.6779, 54.89)),  # 1
    (12.504, 2.0, None),
    (18.8091, 2.3, (1.883, 40.76)),
    (58.5951, 0.7, None),
    (INF, 3.3, None),  # 5
    (INF, 4.0805, None),  # 6: stop
    (INF, 3.25, None),
    (-11.661, 1.95, (1.8081, 22.76)),
    (-28.139, 5.35, (1.755, 52.32)),
    (-14.0532, 0.2, None),  # 10
    (96.6797, 4.6, (1.59319, 67.05)),
    (-45.3228, 38.2938, None),
    (INF, 2.0, (1.5168, 64.12)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.065, 0.0, 0.0, 0.0, 0.0),
    2: (0.8211, -5.9269e-05, -9.5098e-07, 9.7775e-09, -2.2897e-10),
    12: (6.1423, 1.9195e-05, 9.0461e-09, 1.4126e-10, -5.3447e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8867146B2/example-2")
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
# From surface 12, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
