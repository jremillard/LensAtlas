"""US7940478B2/example-1-7: camera lens, 5 elements, 14.26 mm, f/2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 14.26 / 2.83
HALF_FIELD = 31.035

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.0147, 0.9, (1.6779, 54.89)),  # 1
    (5.4694, 0.9, None),
    (7.6437, 1.75, (1.883, 40.76)),
    (30.8895, 0.25, None),
    (INF, 1.6, None),  # 5
    (INF, 2.0676, None),  # 6: stop
    (INF, 1.25, None),
    (-5.1623, 0.95, (1.8081, 22.76)),
    (-14.4718, 2.75, (1.755, 52.32)),
    (-6.7218, 0.2, None),  # 10
    (26.5149, 2.85, (1.59201, 67.02)),
    (-18.8905, 10.5324, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 1.5, None),
    (INF, 1.87, (1.51633, 64.14)),  # 15
    (INF, 0.4, None),
    (INF, 0.7, (1.51633, 64.14)),
    (INF, 0.544916, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.4173, -6.4702e-04, -2.1283e-05, -4.5161e-07, -6.2922e-08),
    12: (4.585, 2.2637e-04, 8.5167e-07, 1.1963e-08, 1.529e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7940478B2/example-1-7")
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
