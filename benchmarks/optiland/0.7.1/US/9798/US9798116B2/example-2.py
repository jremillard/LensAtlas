"""US9798116B2/example-2: miniature camera lens, 5 elements, 4.17 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.17 / 2.2
HALF_FIELD = 36.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.213, None),  # 1: stop
    (2.014, 0.514, (1.544, 55.57)),
    (-37.346, 0.085, None),
    (2.559, 0.22, (1.639, 23.23)),
    (1.583, 0.126, None),  # 5
    (INF, 0.228, (1.535, 55.66)),
    (INF, 0.334, None),
    (88.859, 0.367, (1.544, 55.57)),
    (-2.873, 0.38, None),
    (-0.837, 0.339, (1.639, 23.23)),  # 10
    (-1.177, 0.135, None),
    (2.208, 1.135, (1.544, 55.57)),
    (1.813, 0.54, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.546, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.708e-03, 2.061e-02, -5.672e-02, -5.036e-03, 9.875e-02, -7.472e-02, 0.0),
    3: (0.0, -7.268e-02, 1.205e-01, -9.474e-02, -1.517e-02, 5.516e-02, -4.466e-02, 0.0),
    4: (-29.37, -1.446e-01, 8.857e-02, 4.803e-02, -1.294e-01, 8.495e-03, 1.541e-02, 0.0),
    5: (-9.649, -5.982e-02, -2.712e-02, 1.415e-01, -2.241e-01, 1.327e-01, -2.451e-02, 0.0),
    6: (0.0, -9.294e-03, 2.627e-02, 3.476e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.454e-02, 4.235e-02, 2.168e-02, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.185e-01, -4.313e-02, 3.789e-02, -2.964e-02, 2.574e-02, 7.214e-02, -4.822e-02),
    9: (4.243, -2.503e-02, -6.12e-02, 2.366e-02, 4.859e-02, 2.543e-03, -1.847e-03, 0.0),
    10: (-3.919, -5.027e-02, -1.626e-02, 1.052e-01, -4.351e-02, -4.569e-03, 2.486e-03, -3.554e-04),
    11: (-0.7832, 1.336e-01, -4.001e-02, 2.059e-02, 8.561e-03, -3.125e-03, -2.519e-03, 7.539e-04),
    12: (-20.14, -1.277e-01, 6.972e-02, -4.182e-02, 2.102e-02, -5.891e-03, 8.238e-04, -4.561e-05),
    13: (-8.448, -5.264e-02, 2.013e-02, -7.766e-03, 2.154e-03, -3.836e-04, 3.835e-05, -1.599e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9798116B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
