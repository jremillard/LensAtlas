"""US9671587B2/example-4: miniature camera lens, 4 elements, 4.11 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.11 / 2
HALF_FIELD = 35.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.321, None),  # 1: stop
    (1.763, 0.747, (1.544, 55.57)),
    (-12.64, 0.03, None),
    (11.398, 0.19, (1.635, 23.91)),
    (2.322, 0.501, None),  # 5
    (INF, 0.58, (1.535, 56.16)),
    (INF, 0.387, None),
    (40.964, 0.469, (1.544, 55.57)),
    (-1.715, 0.571, None),
    (-3.98, 0.429, (1.535, 56.16)),  # 10
    (2.103, 0.23, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.6, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2124, 2.005e-03, -6.992e-03, -9.355e-03, -3.074e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -7.788e-02, 3.301e-01, -6.853e-01, 8.469e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.16e-01, 6.162e-01, -9.979e-01, 1.122e+00, -7.857e-01, 2.355e-01),
    5: (-4.827, -1.088e-01, 3.191e-01, -3.254e-01, 2.625e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.526e-01, 3.244e-02, -7.239e-02, 4.605e-02, -2.733e-02, 0.0),
    7: (0.0, -1.391e-01, -1.487e-02, -2.529e-03, -1.321e-03, 0.0, 0.0),
    8: (0.0, 6.474e-03, -4.307e-03, -1.908e-02, 7.613e-03, -1.022e-03, 0.0),
    9: (-5.45, -7.912e-03, 4.796e-02, -2.867e-02, 6.169e-03, -3.491e-04, 0.0),
    10: (0.0, -8.903e-02, 1.602e-02, 3.065e-03, -5.86e-04, 2.797e-06, 0.0),
    11: (-8.828, -7.811e-02, 2.612e-02, -6.599e-03, 9.215e-04, -6.064e-05, 1.052e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671587B2/example-4")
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
