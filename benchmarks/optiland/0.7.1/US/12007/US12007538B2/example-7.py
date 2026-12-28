"""US12007538B2/example-7: camera lens, 16 elements, 34.98 mm, f/1.42. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 34.98 / 1.42
HALF_FIELD = 31.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (67.449, 1.8, (1.68358, 57.1)),  # 1
    (28.221, 8.33, None),
    (96.54, 8.89, (1.99684, 24.5)),
    (-102.08, 1.5, (1.67605, 57.5)),
    (99.143, 5.0, None),  # 5
    (-90.277, 1.5, (1.95906, 17.5)),
    (514.789, 5.0, None),
    (22960.745, 5.0, (1.79759, 42.8)),
    (-63.988, 5.0, None),
    (-32.071, 2.0, (1.70638, 29.4)),  # 10
    (157.991, 9.75, (1.59616, 63.7)),
    (-33.862, 25.84, None),
    (INF, 1.0, None),  # 13: stop
    (41.562, 11.81, (1.72916, 54.7)),
    (-95.765, 0.1, None),  # 15
    (40.619, 5.1, (1.95906, 17.5)),
    (114.67, 1.5, (1.99879, 25.9)),
    (30.0, 15.86, None),
    (-25.852, 2.84, (1.79684, 20.3)),
    (-91.273, 0.1, None),  # 20
    (173.979, 7.0, (1.72916, 54.7)),
    (-25.987, 1.0, None),
    (-178.318, 2.5, (1.69931, 56.2)),
    (-59.74, 1.0, None),
    (-58.367, 3.31, (1.43905, 91.6)),  # 25
    (-32.197, 0.05, None),
    (-82.503, 1.5, (2.0008, 26.7)),
    (100.837, 2.5, None),
    (106.587, 1.5, (1.92446, 32.5)),
    (50.959, 14.11, None),  # 30
    (INF, 1.6, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.03552e-07, -1.30963e-09, -1.62727e-12, 6.39993e-16),
    18: (0.0, 3.58432e-06, 4.49747e-09, 1.82768e-11, 0.0),
    21: (0.0, -1.74935e-06, 1.0169e-08, 0.0, 0.0),
    22: (0.0, 1.11204e-05, -5.64019e-09, 4.10298e-11, 0.0),
    27: (0.906819, -9.33448e-06, -1.57371e-08, -1.04393e-11, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12007538B2/example-7")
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
# From surface 30, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[29:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
