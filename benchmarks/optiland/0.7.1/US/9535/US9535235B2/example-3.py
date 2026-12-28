"""US9535235B2/example-3: miniature camera lens, 5 elements, 2.99 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.99 / 2
HALF_FIELD = 37.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.21, None),  # 1: stop
    (1.282, 0.477, (1.544, 55.57)),
    (20.754, 0.051, None),
    (10.755, 0.185, (1.635, 23.97)),
    (2.539, 0.332, None),  # 5
    (INF, 0.322, (1.535, 56.16)),
    (INF, 0.318, None),
    (-8.022, 0.456, (1.544, 55.57)),
    (-0.825, 0.023, None),
    (2.066, 0.201, (1.535, 56.16)),  # 10
    (0.865, 0.285, None),
    (-2.7187, 0.202, (1.535, 56.16)),
    (3.5886, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.493, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.293, -1.049e-01, 1.231e-01, -9.581e-01, 8.715e-01, 1.106e+00, -2.855e+00),
    3: (0.0, -4.594e-01, 2.171e+00, -7.603e+00, 1.786e+01, -2.483e+01, 1.387e+01),
    4: (0.0, -6.812e-01, 3.685e+00, -1.145e+01, 2.469e+01, -3.313e+01, 1.904e+01),
    5: (-12.71, -2.04e-01, 1.741e+00, -3.786e+00, 6.144e+00, -7.266e+00, 4.255e+00),
    6: (0.0, -3.816e-01, 2.561e-01, -2.727e-01, 9.869e-01, -6.473e-01, 0.0),
    7: (0.0, -3.82e-01, 1.933e-01, -2.178e-01, 2.846e-01, 0.0, 0.0),
    8: (0.0, 5.736e-02, -1.925e-01, 2.738e-04, 1.566e-01, -8.735e-02, 0.0),
    9: (-6.986, -1.275e-01, 1.794e-01, -1.991e-01, 1.463e-01, -4.306e-02, 9.832e-04),
    10: (0.0, -4.381e-01, 1.1e-01, 1.595e-02, -7.046e-03, 2.14e-03, -9.371e-04),
    11: (-9.974, -1.733e-01, 1.042e-01, -4.139e-02, 1.212e-02, -3.154e-03, 3.888e-04),
    12: (0.0, 1.058e-01, -2.174e-02, -2.151e-04, 3.759e-04, 0.0, 0.0),
    13: (0.0, -1.012e-01, 1.478e-02, 8.756e-04, -3.461e-04, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9535235B2/example-3")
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
