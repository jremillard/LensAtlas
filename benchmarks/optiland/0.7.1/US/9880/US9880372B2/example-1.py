"""US9880372B2/example-1: miniature camera lens, 5 elements, 3.1 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.1 / 2.44
HALF_FIELD = 43.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.038, None),  # 1: stop
    (2.307, 0.57, (1.544, 55.57)),
    (-4.389, 0.294, None),
    (-1.941, 0.24, (1.635, 23.91)),
    (-9.257, 0.03, None),  # 5
    (22.028, 0.392, (1.544, 55.57)),
    (-10.164, 0.178, None),
    (-2.074, 0.477, (1.544, 55.57)),
    (-0.88, 0.03, None),
    (3.9, 0.808, (1.544, 55.57)),  # 10
    (0.992, 0.32, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.824, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.499e-02, -1.121e-01, -2.832e-03, -2.021e-01, -2.03e-01, 0.0, 0.0),
    3: (0.0, -2.26e-01, -9.348e-02, 1.82e-02, -1.01e-01, 2.676e-01, -3.692e-01, 0.0),
    4: (0.0, -2.763e-01, 1.893e-01, 9.114e-02, 6.334e-02, -8.906e-02, -1.363e-02, 0.0),
    5: (0.0, -1.582e-01, 2.256e-01, 3.35e-02, -1.695e-01, 1.07e-01, -4.214e-02, 0.0),
    6: (0.0, -1.026e-01, -3.257e-02, 1.811e-01, -9.791e-02, 2.978e-02, -1.99e-02, 0.0),
    7: (0.0, -8.7e-02, -1.003e-02, -1.091e-02, 3.125e-03, 4.941e-03, 8.576e-03, 0.0),
    8: (0.0, 4.407e-02, 3.671e-03, -9.978e-03, -2.229e-03, 2.221e-03, 4.747e-03, 0.0),
    9: (-0.8362, 1.88e-01, -1.021e-01, 9.964e-02, -2.872e-02, 1.054e-02, 2.131e-03, -2.666e-03),
    10: (0.0, -1.546e-01, 3.839e-02, -1.634e-02, 8.434e-03, -1.888e-03, 2.271e-04, -2.389e-05),
    11: (-5.275, -7.491e-02, 2.715e-02, -8.843e-03, 2.001e-03, -3.041e-04, 2.822e-05, -1.308e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9880372B2/example-1")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
