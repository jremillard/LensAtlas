"""US9122040B2/table-13: wide-angle lens, 13 elements, 4.28 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 4.28 / 1.4
HALF_FIELD = 50.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (54.556, 2.0, (1.7725, 49.6)),  # 1
    (20.899, 0.2, None),
    (28.869, 1.854, (1.6935, 53.2)),
    (14.454, 5.882, None),
    (27.128, 1.3, (1.83481, 42.7)),  # 5
    (10.531, 2.521, None),
    (19.785, 3.239, (1.84666, 23.8)),
    (-299.469, 1.0, (1.497, 81.6)),
    (8.028, 6.399, None),
    (-11.451, 1.2, (1.84666, 23.8)),  # 10
    (-16.384, 0.0, None),
    (-60.15, 2.183, (1.8042, 46.5)),
    (-20.674, 0.1, None),
    (12.066, 3.858, (1.5168, 64.2)),
    (-31.02, 1.5, None),  # 15
    (INF, 5.442, None),  # 16: stop
    (-8.631, 0.8, (1.69895, 30)),
    (45.655, 2.624, (1.497, 81.6)),
    (-10.592, 0.257, None),
    (11.267, 3.17, (1.85135, 40.1)),  # 20
    (-28.069, 0.8, None),
    (46.443, 0.8, (1.90366, 31.3)),
    (6.967, 4.006, (1.48749, 70.4)),
    (-18.808, 3.5, None),
    (INF, 1.05, (1.51633, 64.1)),  # 25
    (INF, 2.390227, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.855e-04, -1.162e-06, 5.208e-09, -1.299e-11),
    4: (0.0, 1.524e-04, -1.336e-06, 4.855e-10, -2.753e-12),
    20: (0.0, -4.937e-05, 2.03e-06, -3.32e-08, 2.404e-09),
    21: (0.0, 2.683e-04, 1.13e-06, -5.403e-08, 3.903e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9122040B2/table-13")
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
