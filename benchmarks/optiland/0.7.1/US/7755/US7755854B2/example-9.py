"""US7755854B2/example-9: miniature camera lens, 4 elements, 5.21 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.21 / 2.88
HALF_FIELD = 34.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.994, 1.29, (1.58913, 61.2)),
    (-1.984, 0.07, None),
    (-4.182, 0.5, (1.68893, 31.2)),
    (3.676, 0.65, None),  # 5
    (-3.384, 1.25, (1.5318, 56)),
    (-1.235, 0.25, None),
    (-10.853, 0.78, (1.5318, 56)),
    (1.635, 0.6, None),
    (INF, 0.1, (1.51633, 64.1)),  # 10
    (INF, 0.922669, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.7618, -1.4002e-02, -3.4891e-03, -1.7409e-02, 0.0, 0.0),
    3: (0.70399, 1.6653e-02, -3.0379e-03, 8.2145e-04, 0.0, 0.0),
    4: (-6.389, -3.735e-02, 1.9581e-02, 3.8107e-03, 0.0, 0.0),
    5: (-3.1997, -2.1605e-02, 2.0153e-02, -7.9627e-03, 2.5058e-03, 0.0),
    6: (5.0346, 8.9349e-03, -1.2774e-03, 4.2654e-03, -2.3224e-03, 0.0),
    7: (-3.106, -3.0042e-02, 8.2299e-03, -2.7943e-04, 4.2113e-04, -5.6549e-05),
    8: (8.5628, -2.504e-02, 5.0453e-03, 6.1929e-05, -6.0888e-05, 3.3656e-06),
    9: (-8.962, -2.8208e-02, 4.2876e-03, -5.4084e-04, 3.4845e-05, -8.597e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7755854B2/example-9")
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
