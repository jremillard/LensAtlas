"""US9122040B2/table-10: wide-angle lens, 12 elements, 4.28 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 4.28 / 1.4
HALF_FIELD = 50.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.139, 2.747, (1.7725, 49.6)),  # 1
    (10.844, 9.343, None),
    (41.777, 2.5, (1.83481, 42.7)),
    (7.598, 2.147, None),
    (28.684, 3.662, (1.7552, 27.5)),  # 5
    (-10.352, 1.2, (1.618, 63.4)),
    (38.906, 2.414, None),
    (-8.814, 1.212, (1.92286, 20.9)),
    (-12.839, 0.05, None),
    (98.16, 3.846, (1.5168, 64.2)),  # 10
    (-10.592, 0.618, None),
    (11.336, 3.61, (1.53172, 48.8)),
    (-73.798, 1.8, None),
    (INF, 2.275, None),  # 14: stop
    (-10.617, 0.8, (1.68893, 31.2)),  # 15
    (6.92, 2.98, (1.497, 81.6)),
    (-65.938, 0.494, None),
    (14.972, 3.851, (1.85135, 40.1)),
    (-12.112, 0.8, None),
    (27.352, 0.8, (1.90366, 31.3)),  # 20
    (6.804, 3.835, (1.48749, 70.4)),
    (-34.388, 3.5, None),
    (INF, 1.05, (1.51633, 64.1)),
    (INF, 2.519069, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.934e-05, -1.607e-07, 3.717e-10, 2.933e-13),
    2: (0.0, -2.946e-05, -6.468e-08, -5.532e-09, 0.0),
    18: (0.0, -2.132e-04, -3.463e-07, 2.932e-08, 0.0),
    19: (0.0, 1.445e-04, -3.011e-06, 3.533e-08, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122040B2/table-10")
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
