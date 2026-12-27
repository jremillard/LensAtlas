"""US9638837B2/example-2: miniature camera lens, 5 elements, 2.94 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.94 / 2.45
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.13, None),  # 1: stop
    (1.114, 0.36, (1.544, 55.57)),
    (-8.285, 0.024, None),
    (8.421, 0.23, (1.635, 23.97)),
    (1.4, 0.215, None),  # 5
    (8.294, 0.282, (1.544, 55.57)),
    (-6.616, 0.263, None),
    (-1.771, 0.272, (1.544, 55.57)),
    (-1.966, 0.287, None),
    (1.561, 0.54, (1.535, 56.16)),  # 10
    (1.0247, 0.18, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.523, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.833, 1.536e-01, -1.202e-01, 5.299e-01, -1.836e+00, 7.104e-01, 0.0, 0.0),
    3: (0.0, 3.515e-01, -8.398e-01, -1.431e-01, 1.277e+00, -1.318e+00, 0.0, 0.0),
    4: (-91.53, 2.937e-01, -3.507e-01, -9.248e-01, 1.537e+00, 1.389e+00, -1.427e+00, 0.0),
    5: (0.0, 3.915e-03, 5.71e-01, -9.806e-01, 1.012e+00, 4.396e-01, -1.301e+00, 0.0),
    6: (85.01, -2.085e-01, 3.019e-01, 2.411e-01, 8.279e-01, -1.542e+00, 8.343e-01, 0.0),
    7: (59.51, -2.034e-01, 8.271e-02, 1.645e-01, -4.388e-01, 7.403e-01, 1.414e+00, 0.0),
    8: (-0.4781, 1.602e-01, -7.586e-01, 6.248e-01, -4.188e-01, -2.881e-01, 6.192e-02, -8.097e-01),
    9: (1.007, 4.013e-02, 1.137e-01, -1.831e-01, 3.814e-02, 2.579e-02, 1.484e-02, -2.438e-02),
    10: (-16.57, -2.696e-01, 1.116e-01, -7.084e-03, -5.749e-03, -2.362e-03, 2.36e-04, 3.235e-04),
    11: (-6.059, -1.62e-01, 8.049e-02, -3.218e-02, 5.902e-03, -3.198e-05, -1.356e-04, 1.194e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9638837B2/example-2")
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
