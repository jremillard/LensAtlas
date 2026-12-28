"""US11402608B2/table-31: camera lens, 12 elements, 82.88 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 82.88 / 1.45
HALF_FIELD = 14.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-108.304, 2.7, (1.6134, 44.3)),  # 1
    (103.832, 0.95, None),
    (104.469, 11.5, (1.8919, 37.1)),
    (-320.78, 2.7, None),
    (-190.064, 2.0, (1.6134, 44.3)),  # 5
    (106.668, 11.99, (1.43875, 95)),
    (-146.964, 0.5, None),
    (102.493, 9.6, (1.43875, 95)),
    (-272.102, 21.9, None),
    (52.311, 6.03, (1.8707, 40.7)),  # 10
    (100.068, 0.98, None),
    (31.768, 10.68, (1.43875, 95)),
    (124.059, 1.31, None),
    (111.227, 2.0, (1.65412, 39.7)),
    (22.49, 9.45, None),  # 15
    (INF, 6.2, None),  # 16: stop
    (-35.054, 1.6, (1.64769, 33.8)),
    (40.846, 11.57, (1.8707, 40.7)),
    (-39.317, 1.6, (1.5927, 35.3)),
    (-87.219, 1.47, None),  # 20
    (1412.475, 3.41, (1.7645, 49.1)),
    (-102.648, 37.87, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 0.500814, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -3.453e-07, 5.443e-10, -1.265e-11, 0.0),
    22: (0.0, 1.248e-06, -2.408e-09, -6.832e-13, -1.549e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11402608B2/table-31")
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
